# WildfireWatch — Global Fire Intelligence

A responsive global wildfire-monitoring dashboard built with Leaflet and NASA FIRMS active-fire satellite observations. The site displays near-real-time thermal anomaly detections, filters by observation window and sensor, and summarises confidence and regional activity.

> **Important:** FIRMS points are satellite thermal anomalies, not verified fire perimeters. Detection is not confirmation, and this project is not an emergency warning or response service.

## Live website

After enabling GitHub Pages with **GitHub Actions** as the build/deployment source, the site will be available at:

`https://vishalravi2k-amc.github.io/global-wildfire-tracker/`

## Features

- Dark, responsive dashboard with interactive global map.
- NASA FIRMS VIIRS and MODIS active-fire feeds.
- 24-hour, 48-hour and 7-day time filters.
- Satellite-source filter, confidence styling and clickable detection details.
- Summary metrics, regional distribution and confidence breakdown.
- Scheduled data refresh through GitHub Actions; the browser reads a static JSON snapshot.
- No API key is exposed in frontend JavaScript.

## Setup

1. Create a free NASA FIRMS MAP_KEY at [NASA FIRMS](https://firms.modaps.eosdis.nasa.gov/api/area/).
2. In this repository, open **Settings → Secrets and variables → Actions → New repository secret**.
3. Name the secret `FIRMS_MAP_KEY` and paste the key as its value.
4. Open **Settings → Pages** and choose **GitHub Actions** as the build and deployment source.
5. Open **Actions → Refresh NASA FIRMS data → Run workflow** to fetch the first dataset. The scheduled workflow runs every three hours.
6. The **Deploy WildfireWatch** workflow publishes the site to GitHub Pages after each push to `main`.

The data workflow also runs on a schedule and commits `data/fires.json` only when the snapshot changes. If the secret is absent or the NASA service is temporarily unavailable, the workflow fails visibly rather than publishing fabricated observations.

## Data sources

- [NASA FIRMS](https://firms.modaps.eosdis.nasa.gov/) — Fire Information for Resource Management System.
- [FIRMS Area API](https://firms.modaps.eosdis.nasa.gov/api/area/) — CSV observations for a requested region and recent day window.
- Sensors: VIIRS Suomi-NPP, VIIRS NOAA-20, VIIRS NOAA-21 and MODIS.

## Repository structure

```
.
├── .github/workflows/
│   ├── deploy.yml
│   └── refresh-firms.yml
├── data/fires.json
├── docs/
│   ├── DATA.md
│   └── ARCHITECTURE.md
├── index.html
├── styles.css
└── app.js
```

## Limitations and responsible use

- Near-real-time products can be revised and may have observation latency.
- Cloud cover, satellite overpass timing, pixel size and detection thresholds affect what is observed.
- A thermal anomaly can be a wildfire, agricultural burn, industrial heat source or another hot target.
- Confidence categories are sensor/product-specific and should not be treated as a probability of danger.
- Do not use this dashboard alone for evacuation, dispatch or life-safety decisions. Follow local authorities and official emergency services.

## License

MIT — see [LICENSE](LICENSE). NASA data and third-party map tiles remain subject to their respective terms and attribution requirements.