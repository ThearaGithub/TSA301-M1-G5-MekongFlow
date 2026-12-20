"""Preview fetch of GloFAS v4 river discharge at Kratie, Cambodia.

Uses the Open-Meteo Flood API, which serves the GloFAS v4 river discharge
series without an account. This is a PREVIEW only: the registered data source
for the project is the Copernicus EWDS dataset
https://ewds.climate.copernicus.eu/datasets/cems-glofas-historical
(DOI 10.24381/cds.a4fdd6b9), and the final analysis should be reproducible
from that download (see fetch_glofas.py once CDS credentials exist).

Output
------
data/raw/kratie_glofas_daily_openmeteo.json   raw API response
data/processed/kratie_glofas_monthly.csv      monthly mean discharge
"""

from __future__ import annotations

from datetime import date
import json
import pathlib
import urllib.parse
import urllib.request

import pandas as pd

# Main Mekong channel just upstream of Kratie. This matters: the cell nearest
# Kratie TOWN (12.48N, 106.02E) is a small tributary carrying only ~4 m3/s, while
# the main-channel cell (~7 km west) carries 2,000-22,000 m3/s. The API snaps
# this request to the grid cell centred at 12.525 N, 105.925 E.
#
# This is a NEIGHBOURING main-channel cell, not the official Copernicus cell
# (12.475-12.525 N, 106.025-106.050 E) used by fetch_glofas.py. Always verify
# the grid cell is on the main stem before trusting a GloFAS extraction.
LATITUDE = 12.50
LONGITUDE = 105.95
START = "1984-01-01"
# Run to the current date so the series includes the latest complete months.
END = date.today().isoformat()

ROOT = pathlib.Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
PROCESSED = ROOT / "data" / "processed"

API = "https://flood-api.open-meteo.com/v1/flood"


def fetch() -> dict:
    params = {
        "latitude": LATITUDE,
        "longitude": LONGITUDE,
        "daily": "river_discharge",
        "start_date": START,
        "end_date": END,
    }
    url = f"{API}?{urllib.parse.urlencode(params)}"
    with urllib.request.urlopen(url, timeout=120) as response:
        return json.loads(response.read().decode("utf-8"))


def main() -> None:
    RAW.mkdir(parents=True, exist_ok=True)
    PROCESSED.mkdir(parents=True, exist_ok=True)

    payload = fetch()
    if "daily" not in payload:
        raise SystemExit(f"Unexpected API response: {payload}")
    (RAW / "kratie_glofas_daily_openmeteo.json").write_text(
        json.dumps(payload, indent=1), encoding="utf-8"
    )

    daily = pd.DataFrame(
        {
            "date": pd.to_datetime(payload["daily"]["time"]),
            "discharge_m3s": payload["daily"]["river_discharge"],
        }
    )
    daily = daily.dropna(subset=["discharge_m3s"]).set_index("date")

    monthly = (
        daily["discharge_m3s"]
        .resample("MS")
        .mean()
        .to_frame("discharge_m3s")
        .assign(year=lambda d: d.index.year, month=lambda d: d.index.month)
    )
    out = PROCESSED / "kratie_glofas_monthly.csv"
    monthly.to_csv(out, date_format="%Y-%m-%d")

    print(f"grid cell returned: {payload.get('latitude')}, {payload.get('longitude')}")
    print(f"daily observations: {len(daily)}  ({daily.index.min().date()} to {daily.index.max().date()})")
    print(f"monthly observations: {len(monthly)}  written to {out}")
    print(f"discharge range: {monthly['discharge_m3s'].min():.0f} to {monthly['discharge_m3s'].max():.0f} m3/s")
    print("\nmean by calendar month (checking the monsoon peak):")
    print(monthly.groupby("month")["discharge_m3s"].mean().round(0).to_string())


if __name__ == "__main__":
    main()
