# Architecture

## Overview

WildfireWatch is a static frontend plus a scheduled data-ingestion workflow.

```
NASA FIRMS Area API
        |
        v
GitHub Actions (FIRMS_MAP_KEY secret)
        |
        v
scripts/fetch_firms.py
        |
        v
data/fires.json  ---> GitHub Pages static hosting
                         |
                         v
               Leaflet + OpenStreetMap/CARTO
                         |
                         v
             Filters, metrics, regional summaries
```

## Frontend

- `index.html`: semantic page sections and dashboard layout.
- `styles.css`: responsive dark visual system.
- `app.js`: JSON loading, filtering, Leaflet markers and summaries.
- Leaflet is used for map rendering; CARTO dark basemap tiles are attributed in the map.

## Automation

- `refresh-firms.yml`: scheduled/manual ingestion, installs Python dependencies, runs the downloader and commits changed data.
- `deploy.yml`: deploys the repository root to GitHub Pages after pushes to main.
- NASA credentials are stored as GitHub Actions secrets and are never sent to the visitor's browser.

## Reliability

The frontend displays an explicit unavailable state if the JSON feed cannot be loaded. The ingestion job fails on missing credentials, non-success HTTP responses, or empty/unexpected feeds. It does not substitute simulated data.
