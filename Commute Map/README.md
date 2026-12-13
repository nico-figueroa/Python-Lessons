# Commute Map

This exercise builds an interactive travel-time map for the Puget Sound region. It combines driving and walking isochrones with ferry and Link light rail connections to show commute reachability from a configured home location.

## Map preview

The image below is cropped from the generated map to focus on the isochrone coverage. The colored lines are the ferry and Link connections.

![Cropped preview of the Puget Sound commute isochrones](commute_map_isochrones.png)

[Open the full interactive map](commute_multimodal_isochrones.html).

## What the script does

[`commute_map.py`](commute_map.py) uses OpenRouteService to calculate travel-time areas and Folium to render them as an interactive Leaflet map:

- Draws driving coverage from the configured home location: up to 50 minutes in green and an approximate 75-minute zone in yellow. Driving calculations avoid ferries.
- Draws 10-minute walking catchments in green and 10–20-minute walking areas in yellow around Link light rail stations on the 1 and 2 Lines.
- Subtracts water bodies from the walking areas using `water_mask.geojson`.
- Draws illustrative connections for the Southworth–Seattle and Port Orchard–Bremerton–Seattle fast ferries, plus Seattle–Bellevue via Link. These lines connect selected points and do not represent routed paths, schedules, or travel times.
- Saves the result as `commute_multimodal_isochrones.html`. Isochrone data is also cached in `isochrone_cache.json` to avoid repeating matching API requests.

## Run it

From the repository root, install the required Python packages and enter the project folder:

```powershell
python -m pip install requests folium shapely python-dotenv
cd "Commute Map"
```

Create or update a `.env` file in `Commute Map` with your own keys:

```dotenv
ORS_API_KEY=your_openrouteservice_api_key
CARTO_BASEMAP_KEY=your_carto_basemap_key
```

The public OpenRouteService API requires `ORS_API_KEY`. `CARTO_BASEMAP_KEY` is required for the basemap. Keep real keys private; do not put them in documentation or commit them to source control.

Generate the map by running the script from the `Commute Map` folder:

```powershell
python commute_map.py
```

The script writes `commute_multimodal_isochrones.html` to the current folder. Open it in a browser to pan and zoom the map and hover over shapes or connection lines for labels. The HTML contains the generated map data, but loads its map tiles and JavaScript/CSS libraries from online services, so viewing it requires an internet connection.

### Optional: use the local OpenRouteService

The `ors-docker` folder includes a Docker Compose setup that uses the included Puget Sound OpenStreetMap extract. Start it from the `Commute Map` folder:

```powershell
docker compose -f ors-docker/docker-compose.yml up -d
```

Then add this URL to `.env` to send isochrone requests to the local service instead of the public API:

```dotenv
ORS_BASE_URL=http://localhost:8080/ors
```

The local service may take time to build its routing graph the first time it starts. The CARTO basemap key is still needed to render the map tiles.
