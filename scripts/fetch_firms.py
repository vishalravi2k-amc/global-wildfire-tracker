#!/usr/bin/env python3
"""Download seven recent days of global NASA FIRMS active-fire CSV products."""
import csv, io, json, os, sys
from datetime import datetime, timedelta, timezone
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

MAP_KEY = os.environ.get("FIRMS_MAP_KEY", "").strip()
PRODUCTS = ["VIIRS_SNPP_NRT", "VIIRS_NOAA20_NRT", "VIIRS_NOAA21_NRT", "MODIS_NRT"]
OUT = Path("data/fires.json")

def download(product: str, day_range: int, date: str | None = None) -> list[dict]:
    suffix = f"/{date}" if date else ""
    url = f"https://firms.modaps.eosdis.nasa.gov/api/area/csv/{MAP_KEY}/{product}/world/{day_range}{suffix}"
    req = Request(url, headers={"User-Agent": "WildfireWatch/1.0 (GitHub Actions)"})
    with urlopen(req, timeout=60) as response:
        raw = response.read().decode("utf-8-sig")
    if not raw.strip():
        raise RuntimeError(f"{product}: NASA returned an empty response")
    reader = csv.DictReader(io.StringIO(raw))
    if not reader.fieldnames or not {"latitude", "longitude"}.issubset(set(reader.fieldnames)):
        raise RuntimeError(f"{product}: unexpected CSV schema: {reader.fieldnames}")
    rows = []
    for row in reader:
        try:
            row["latitude"] = float(row["latitude"])
            row["longitude"] = float(row["longitude"])
        except (TypeError, ValueError):
            continue
        row["satellite"] = product
        rows.append(row)
    return rows

def main() -> None:
    if not MAP_KEY:
        sys.exit("Missing FIRMS_MAP_KEY. Add it under Settings → Secrets and variables → Actions.")
    all_rows, errors = [], []
    older_start = (datetime.now(timezone.utc).date() - timedelta(days=6)).isoformat()
    for product in PRODUCTS:
        try:
            # NASA limits each Area API request to five days. Combine 5 recent
            # days with the 2 preceding days for the dashboard's full 7-day window.
            rows = download(product, 5) + download(product, 2, older_start)
            print(f"{product}: {len(rows)} observations across seven days")
            all_rows.extend(rows)
        except (HTTPError, URLError, TimeoutError, RuntimeError) as exc:
            errors.append(f"{product}: {exc}")
    if not all_rows:
        sys.exit("No observations downloaded. " + " | ".join(errors))
    unique = {}
    for row in all_rows:
        key = (row.get("satellite"), row.get("latitude"), row.get("longitude"), row.get("acq_date"), row.get("acq_time"))
        unique[key] = row
    OUT.parent.mkdir(parents=True, exist_ok=True)
    payload = {"generated_at": datetime.now(timezone.utc).isoformat(), "source": "NASA FIRMS Area API", "products": PRODUCTS, "count": len(unique), "fires": list(unique.values()), "warnings": errors}
    OUT.write_text(json.dumps(payload, separators=(",", ":")), encoding="utf-8")
    print(f"Wrote {len(unique)} unique observations to {OUT}")
    if errors:
        print("Warnings: " + " | ".join(errors))

if __name__ == "__main__":
    main()
