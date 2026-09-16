import os # For environment variable access
import re # For robust HTML cleanup via regex
import json # For persisting the isochrone cache to disk
import time # For pacing requests and retry backoff
import requests # For making HTTP requests to the ORS API
import folium # For creating interactive maps
from shapely.geometry import shape # For geometric operations
from shapely.ops import unary_union # For combining multiple polygons into one
from dotenv import load_dotenv # For loading environment variables from a .env file

# ---------------------------------------------------------
# Load API keys
# ---------------------------------------------------------
load_dotenv()
ORS_API_KEY = os.getenv("ORS_API_KEY")
CARTO_BASEMAP_KEY = os.getenv("CARTO_BASEMAP_KEY")
# Point this at a self-hosted ORS Docker instance (e.g. http://localhost:8080/ors) to bypass the public quota
ORS_BASE_URL = os.getenv("ORS_BASE_URL", "https://api.openrouteservice.org").rstrip("/")
USING_LOCAL_ORS = "openrouteservice.org" not in ORS_BASE_URL

if ORS_API_KEY is None and not USING_LOCAL_ORS:
    raise RuntimeError("ORS_API_KEY missing from .env")
if CARTO_BASEMAP_KEY is None:
    raise RuntimeError("CARTO_BASEMAP_KEY missing from .env")

# ---------------------------------------------------------
# Coordinates (lon, lat)
# ---------------------------------------------------------
home = (-122.5740, 47.4939)
southworth = (-122.5015, 47.5055)
port_orchard_dock = (-122.6370, 47.5401)
bremerton = (-122.6260, 47.5653)
seattle_pier50 = (-122.3377, 47.6025)
bellevue = (-122.1919, 47.6153)

# Transit stations
# Link light rail stations in Seattle area

# 2 Line
Judkins_Park_station = (-122.3030, 47.5950)
Mercer_Island_station = (-122.2246, 47.5808)
South_Bellevue_station = (-122.190278, 47.586389)
East_Main_station = (-122.191111, 47.608056)
Bellevue_station = (-122.191944, 47.615278)
Wilburton_station = (-122.183889, 47.618056)
Spring_District_station = (-122.178611, 47.623611)
BelRed_station = (-122.165833, 47.624444)
Overlake_station = (-122.138889, 47.636389)
Redmond_tech_station = (-122.133611, 47.644722)
Downtown_Redmond_station = (-122.120156, 47.672240)

# 1 Line
intl_distr_station = (-122.3345, 47.6050)
stadium_station = (-122.3330, 47.5950)
SODO_station = (-122.3320, 47.5860)
Beacon_Hill_station = (-122.3110, 47.5770)
Mount_baker_station = (-122.3000, 47.6450)
Columbia_City_station = (-122.3070, 47.5500)
Othello_station = (-122.2950, 47.5370)
Rainier_Beach_station = (-122.2880, 47.5400)
Tukwila_station = (-122.2960, 47.5110)
SeaTac_station = (-122.3010, 47.4470)
Angle_Lake_station = (-122.3080, 47.4400)

pioneer_square_station = (-122.3321, 47.6015)
symphony_station = (-122.3325, 47.6010)
westlake_station = (-122.3380, 47.6150)
capitol_hill_station = (-122.3210, 47.6250)
university_of_washington_station = (-122.3030, 47.6550)
u_district_station = (-122.3130, 47.6600)
roosevelt_station = (-122.3170, 47.6700)
northgate_station = (-122.3200, 47.7080)

# All Link light rail stations, keyed by display name, used for the walking catchments below
LINK_STATIONS = {
    "Judkins Park": Judkins_Park_station,
    "Mercer Island": Mercer_Island_station,
    "South Bellevue": South_Bellevue_station,
    "East Main": East_Main_station,
    "Bellevue": Bellevue_station,
    "Wilburton": Wilburton_station,
    "Spring District": Spring_District_station,
    "BelRed": BelRed_station,
    "Overlake": Overlake_station,
    "Redmond Tech": Redmond_tech_station,
    "Downtown Redmond": Downtown_Redmond_station,
    "International District": intl_distr_station,
    "Stadium": stadium_station,
    "SODO": SODO_station,
    "Beacon Hill": Beacon_Hill_station,
    "Mount Baker": Mount_baker_station,
    "Columbia City": Columbia_City_station,
    "Othello": Othello_station,
    "Rainier Beach": Rainier_Beach_station,
    "Tukwila": Tukwila_station,
    "SeaTac": SeaTac_station,
    "Angle Lake": Angle_Lake_station,
    "Pioneer Square": pioneer_square_station,
    "Symphony": symphony_station,
    "Westlake": westlake_station,
    "Capitol Hill": capitol_hill_station,
    "University of Washington": university_of_washington_station,
    "U District": u_district_station,
    "Roosevelt": roosevelt_station,
    "Northgate": northgate_station,
}

# ---------------------------------------------------------
# ORS Isochrone helper (disk-cached so reruns don't re-spend daily quota)
# ---------------------------------------------------------
CACHE_FILE = "isochrone_cache.json"
try:
    with open(CACHE_FILE, "r", encoding="utf-8") as f:
        _isochrone_cache = json.load(f)
except (FileNotFoundError, json.JSONDecodeError):
    _isochrone_cache = {}

def _cache_key(lon, lat, minutes, profile, smoothing, avoid_features):
    avoid_key = ",".join(avoid_features) if avoid_features else "none"
    return f"{profile}:{round(lon, 5)}:{round(lat, 5)}:{minutes}:{smoothing}:{avoid_key}"

def get_isochrone(lon, lat, minutes, profile="driving-car", smoothing=0.5, avoid_features=None, max_retries=5):
    key = _cache_key(lon, lat, minutes, profile, smoothing, avoid_features)
    if key in _isochrone_cache:
        print(f"  Using cached isochrone for {key}")
        return shape(_isochrone_cache[key])

    url = f"{ORS_BASE_URL}/v2/isochrones/{profile}"
    headers = {"Authorization": str(ORS_API_KEY)} if ORS_API_KEY else {}
    payload = {
        "locations": [[lon, lat]],
        "range": [minutes * 60],
        "range_type": "time",
        "units": "m",
        "attributes": ["area"],
        "smoothing": smoothing
    }
    if avoid_features:
        payload["options"] = {"avoid_features": avoid_features}
    for attempt in range(1, max_retries + 1):
        resp = requests.post(url, json=payload, headers=headers)
        if resp.status_code in (403, 429):
            # ORS daily/monthly quota exhaustion is not fixed by retrying; fail fast
            if "quota" in resp.text.lower():
                raise RuntimeError(
                    f"ORS quota exceeded for {key}. Wait for your quota to reset or use a different "
                    f"API key before rerunning; already-fetched isochrones are cached in {CACHE_FILE}. "
                    f"Server response: {resp.text[:200]}"
                )
            # Otherwise this is a transient per-minute rate limit; back off and retry
            if attempt < max_retries:
                wait = 2 ** attempt
                print(f"  ORS rate limit hit ({resp.status_code}): {resp.text[:200]} -- retrying in {wait}s (attempt {attempt}/{max_retries})")
                time.sleep(wait)
                continue
        resp.raise_for_status()
        data = resp.json()
        polys = [shape(feat["geometry"]) for feat in data["features"]]
        geom = unary_union(polys)
        _isochrone_cache[key] = geom.__geo_interface__
        with open(CACHE_FILE, "w", encoding="utf-8") as f:
            json.dump(_isochrone_cache, f)
        return geom
    raise RuntimeError("get_isochrone: exhausted retries without a response")

def pick_boundary_point(geom):
    if geom.geom_type == "Polygon":
        return list(geom.exterior.coords)[0]
    elif geom.geom_type == "MultiPolygon":
        poly = list(geom.geoms)[0]
        return list(poly.exterior.coords)[0]
    else:
        raise ValueError(f"Unsupported geometry type: {geom.geom_type}")


# Minimum delay between ORS requests to stay under the free-tier rate limit
REQUEST_DELAY_SECONDS = 1.5

# ---------------------------------------------------------
# Car commute zones (green ≤50, yellow ≤75 via 60+15)
# ---------------------------------------------------------
print("Fetching 50 min driving isochrone from home...")
iso_car_50 = get_isochrone(home[0], home[1], 50, profile="driving-car", avoid_features=["ferries"])
time.sleep(REQUEST_DELAY_SECONDS)

print("Fetching 60 min driving isochrone from home...")
iso_car_60 = get_isochrone(home[0], home[1], 60, profile="driving-car", avoid_features=["ferries"])
time.sleep(REQUEST_DELAY_SECONDS)

b_lon, b_lat = pick_boundary_point(iso_car_60)
print("Fetching 15 min driving isochrone from the 60 min boundary...")
iso_car_15 = get_isochrone(b_lon, b_lat, 15, profile="driving-car", avoid_features=["ferries"])
time.sleep(REQUEST_DELAY_SECONDS)
iso_car_75 = unary_union([iso_car_60, iso_car_15])

# ---------------------------------------------------------
# Link station walking catchments (10 & 20 min, foot-walking, no smoothing to avoid water bleed)
# ---------------------------------------------------------
link_station_isochrones = {}
link_station_isochrones_10_20 = {}

# Water bodies (Puget Sound, Elliott Bay, Lake Washington, Lake Union, etc.) fetched from
# OSM via Overpass and unioned into WATER_MASK_FILE; subtracted so walking isochrones near
# the waterfront don't bleed onto water.
WATER_MASK_FILE = "water_mask.geojson"
try:
    with open(WATER_MASK_FILE, "r", encoding="utf-8") as f:
        water_mask = shape(json.load(f))
except FileNotFoundError:
    print(f"  WARNING: {WATER_MASK_FILE} not found; walking isochrones may bleed over water")
    water_mask = None

for name, coords in LINK_STATIONS.items():
    print(f"Fetching 10 min walking isochrone for {name} station...")
    iso_10 = get_isochrone(coords[0], coords[1], 10, profile="foot-walking", smoothing=0)
    time.sleep(REQUEST_DELAY_SECONDS)

    print(f"Fetching 20 min walking isochrone for {name} station...")
    iso_20 = get_isochrone(coords[0], coords[1], 20, profile="foot-walking", smoothing=0)
    time.sleep(REQUEST_DELAY_SECONDS)

    if water_mask is not None:
        iso_10 = iso_10.difference(water_mask)
        iso_20 = iso_20.difference(water_mask)

    link_station_isochrones[name] = iso_10
    link_station_isochrones_10_20[name] = iso_20.difference(iso_10)

# ---------------------------------------------------------
# Build map
# ---------------------------------------------------------
m = folium.Map(
    location=(home[1], home[0]),
    zoom_start=9,
    tiles=f"https://basemaps.cartocdn.com/rastertiles/voyager/{{z}}/{{x}}/{{y}}.png?key={CARTO_BASEMAP_KEY}",
    attr="&copy; CARTO &copy; OpenStreetMap"
)

def add_iso(map_obj, geom, color, fill_color, label, opacity=0.25):
    if geom is None or geom.is_empty:
        return
    geoms = [geom] if geom.geom_type == "Polygon" else [g for g in geom.geoms if g.geom_type == "Polygon"]
    for g in geoms:
        folium.GeoJson(
            g.__geo_interface__,
            style_function=lambda x, c=color, fc=fill_color, op=opacity: {
                "color": c,
                "weight": 2,
                "fillColor": fc,
                "fillOpacity": op,
            },
            tooltip=label
        ).add_to(map_obj)

# Car zones
add_iso(m, iso_car_50, "#33aa33", "#66cc66", "≤50 min driving (green)")
add_iso(m, iso_car_75, "#cccc33", "#ffff99", "≤75 min driving (yellow)")

# Link station 10-minute walking catchments
for name, geom in link_station_isochrones.items():
    add_iso(m, geom, "#33aa33", "#66cc66", f"≤10 min walk to {name} station", opacity=0.35)

# Link station 10-20 minute walking catchments
for name, geom in link_station_isochrones_10_20.items():
    add_iso(m, geom, "#cccc33", "#ffff99", f"10-20 min walk to {name} station", opacity=0.25)

# ---------------------------------------------------------
# Draw ferry + Link chains
# ---------------------------------------------------------
def draw_chain(map_obj, points, color, label):
    folium.PolyLine(points, color=color, weight=5, tooltip=label).add_to(map_obj)

draw_chain(
    m,
    [(home[1], home[0]), (southworth[1], southworth[0]), (seattle_pier50[1], seattle_pier50[0])],
    "blue",
    "Southworth → Seattle Fast Ferry"
)

draw_chain(
    m,
    [(home[1], home[0]), (port_orchard_dock[1], port_orchard_dock[0]),
     (bremerton[1], bremerton[0]), (seattle_pier50[1], seattle_pier50[0])],
    "purple",
    "Port Orchard → Bremerton → Seattle Fast Ferry"
)

draw_chain(
    m,
    [(seattle_pier50[1], seattle_pier50[0]), (bellevue[1], bellevue[0])],
    "orange",
    "Seattle → Eastside via Link"
)

# ---------------------------------------------------------
# Save map
# ---------------------------------------------------------
output_file = "commute_multimodal_isochrones.html"
m.save(output_file)

with open(output_file, "r", encoding="utf-8") as f:
    html = f.read()

html = html.replace('maximum-scale=1.0, user-scalable=no', '')
html = re.sub(
    r'<meta[^>]*http-equiv="Content-Type"[^>]*content="text/html;[^>]*>\s*',
    '<meta charset="utf-8">\n',
    html
)
html = html.replace("<html>", '<html lang="en">')
if "<title>" not in html:
    html = html.replace("<head>", "<head><title>Commute Multimodal Isochrones</title>")

with open(output_file, "w", encoding="utf-8") as f:
    f.write(html)

print("Map generated and cleaned:", output_file)