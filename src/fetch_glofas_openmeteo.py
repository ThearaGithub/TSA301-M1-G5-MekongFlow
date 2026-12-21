"""Fetch GloFAS v4 river discharge at Kratie, Cambodia, from Open-Meteo.

The Open-Meteo Flood API serves daily river discharge from the GloFAS v4
reanalysis (Copernicus Emergency Management Service) on a 0.05 degree grid
without an account. This script retrieves the series for the Mekong
main-channel cell beside Kratie town and aggregates it to monthly means.

Selected cell
-------------
Request point: 12.52 N, 105.96 E.
Returned GloFAS grid cell: 12.525 N, 105.975 E (0.05 degree cell, ~5.5 km),
which contains the visible Mekong main channel and floodplain next to Kratie
town and carries main-stem discharge (~3,800 m3/s at request time; mean
~12,230 m3/s over 1997-2026). Cells directly over the east-bank channel near
the town centre return near-zero discharge in GloFAS, so the selected cell is
the best-water cell that carries real main-stem flow.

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

LATITUDE = 12.52
LONGITUDE = 105.96
EXPECTED_CELL = (12.525, 105.975)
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

    cell = (float(payload["latitude"]), float(payload["longitude"]))
    if abs(cell[0] - EXPECTED_CELL[0]) > 1e-3 or abs(cell[1] - EXPECTED_CELL[1]) > 1e-3:
        raise SystemExit(
            f"Unexpected grid cell {cell}; expected {EXPECTED_CELL}. "
            "Check the request coordinates before using this series."
        )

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
