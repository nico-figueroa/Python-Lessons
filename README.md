# 🐍 Python ![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white) Lessons
A collection of Python exercises, university assignments, and personal learning projects. This repository reflects my progression in Python fundamentals, data analysis, notebook workflows, and structured problem‑solving — sometimes independently, sometimes assisted by AI systems like Copilot.

## 📘 About This Repository
These lessons demonstrate my ability to work with Python, Jupyter Notebooks, data structures, analysis techniques, and visualization tools. Some notebooks follow strict academic instructions from UW coursework, while others include personal exploration or refactoring.

All licenses and academic guidelines are respected and referenced when appropriate. Contents may be reused under an open license.
![License: BSD 3-Clause](https://img.shields.io/badge/License-BSD%203--Clause-orange)

## 📂 Main Projects

### IMT511 Assignments
* Assignment 3 — Catalog Searching
* Assignment 4 — Network Analysis
* Assignment 5 — Climate Change

Each notebook demonstrates data processing, analysis, visualization, and structured reasoning.

### 🗺️ Commute Map
An interactive multimodal commute isochrone map for the Puget Sound region, built with [OpenRouteService](https://openrouteservice.org/) and [Folium](https://python-visualization.github.io/folium/). Located in [`Commute Map/`](Commute%20Map/).

* Generates driving isochrones (car commute zones, ferry-excluded) from a home location, and walking isochrones (10 and 20 minutes) around every Link light rail station on the 1 Line and 2 Line, clipped to real OpenStreetMap water bodies so they never bleed onto Puget Sound, Lake Washington, or Lake Union.
* Draws ferry and light rail connection chains between key transit hubs.
* Renders everything as a standalone interactive HTML map ([`commute_multimodal_isochrones.html`](Commute%20Map/commute_multimodal_isochrones.html)).
* Includes a self-hosted [OpenRouteService Docker setup](Commute%20Map/ors-docker/) (regional OSM extract, no elevation lookups) so isochrone requests aren't limited by the public API's daily quota.
* Caches every fetched isochrone to disk (`isochrone_cache.json`) so re-running the script doesn't re-spend API quota on data already retrieved.

### Codecademy Data Structures
Exercises on typical data structure algorithms.

## 📚 Learning Sources

* UW assignments
* Online documentation and tutorials
* AI‑generated content (primarily Copilot)
* Personal experimentation
* Codecademy

## 🛠️ Technologies Practiced

* ![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
* ![Jupyter](https://img.shields.io/badge/Jupyter-F37626?logo=jupyter&logoColor=white)
* ![Data Analysis](https://img.shields.io/badge/Data%20Analysis-blue)
* ![Network Analysis](https://img.shields.io/badge/Network%20Analysis-green)
* ![Learning](https://img.shields.io/badge/Python-Learning-blue)
* ![Visualization](https://img.shields.io/badge/Visualization-FF6F00?logo=plotly&logoColor=white)
* ![APIs](https://img.shields.io/badge/APIs-0052CC?logo=api&logoColor=white)
* ![Environment Management](https://img.shields.io/badge/Environment%20Management-4B8BBE?logo=python&logoColor=white)
* ![Geospatial Mapping](https://img.shields.io/badge/Geospatial%20Mapping-2E7D32?logo=googlemaps&logoColor=white)
* ![Docker](https://img.shields.io/badge/Docker-2496ED?logo=docker&logoColor=white)

## 📨 Contact
* Name: Nicolas Figueroa
* Email: nitem18@hotmail.com
