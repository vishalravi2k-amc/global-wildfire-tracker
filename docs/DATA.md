# Data dictionary and NASA FIRMS integration

## Source

WildfireWatch retrieves global active-fire CSV files from the NASA FIRMS Area API. The workflow requests three recent-day products:

- `VIIRS_SNPP_NRT` — Visible Infrared Imaging Radiometer Suite on Suomi-NPP.
- `VIIRS_NOAA20_NRT` — VIIRS on NOAA-20.
- `VIIRS_NOAA21_NRT` — VIIRS on NOAA-21.
- `MODIS_NRT` — Moderate Resolution Imaging Spectroradiometer.

The exact product availability and latency can vary. FIRMS documentation is authoritative for product names, API limits, and field meanings.

## Pipeline

1. GitHub Actions starts on a three-hour schedule or manual dispatch.
2. The workflow reads `FIRMS_MAP_KEY` from repository Actions secrets.
3. A Python script downloads the latest global CSV for each configured product.
4. Rows are normalised and de-duplicated into `data/fires.json`.
5. The data snapshot is committed only if it changed.
6. The static frontend fetches that JSON file and renders detections.

The key is used only in the server-side workflow. Never place it in `app.js`, HTML, committed JSON, or public issue comments.

## Fields

| Field | Meaning |
|---|---|
| latitude / longitude | Detection coordinate in decimal degrees |
| acq_date / acq_time | Acquisition date and UTC time |
| satellite | Sensor/platform product identifier |
| confidence | Product confidence category/value |
| brightness | Sensor brightness temperature in kelvin, where provided |
| frp | Fire Radiative Power in MW, where provided |
| daynight | Day/night flag, where provided |

The UI preserves source values rather than attempting to convert confidence into a risk score. Missing fields are displayed as unknown.

## Interpretation

A FIRMS active-fire point is a pixel-level thermal anomaly. It is not a polygon, a fire front, a building-impact estimate, or a guaranteed wildfire. A single incident can generate many detections across scans; one incident may also be missed. Avoid interpreting raw point counts as fire counts or severity.
