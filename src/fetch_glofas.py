"""Download the official Copernicus GloFAS river discharge series at Kratie.

Source: CEMS Early Warning Data Store, dataset "cems-glofas-historical"
        https://ewds.climate.copernicus.eu/datasets/cems-glofas-historical
        DOI 10.24381/cds.a4fdd6b9

Requirements
------------
1. Free account at https://ewds.climate.copernicus.eu
2. Licence accepted once on the dataset's Download tab (otherwise HTTP 403).
3. Credentials in ~/.cdsapirc:
       url: https://ewds.climate.copernicus.eu/api
       key: <your key>
4. pip install cdsapi xarray netCDF4 pandas

Usage
-----
    python src/fetch_glofas.py                 # 1979 -> 2025
    python src/fetch_glofas.py --start-year 1997

Output
------
data/raw/glofas_kratie_daily.nc          gridded daily discharge
data/processed/glofas_kratie_monthly.csv monthly mean discharge
"""

from __future__ import annotations

import argparse
import datetime as dt
import pathlib

import cdsapi
import pandas as pd
import xarray as xr

# Main Mekong channel just upstream of Kratie. The cell nearest Kratie TOWN
# (12.48N, 106.02E) is a tributary carrying only a few m3/s, so the box is
# deliberately centred slightly west.
AREA = [12.65, 105.85, 12.40, 106.10]  # N, W, S, E (numbers, not strings)
VARIABLE = "average_river_discharge_in_the_last_24_hours"

ROOT = pathlib.Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
PROCESSED = ROOT / "data" / "processed"

DATASET = "cems-glofas-historical"


def download(start_year: int, end_year: int, target: pathlib.Path) -> None:
    client = cdsapi.Client()
    years = [str(y) for y in range(start_year, end_year + 1)]
    months = [f"{m:02d}" for m in range(1, 13)]
    days = [f"{d:02d}" for d in range(1, 32)]

    client.retrieve(
        DATASET,
        {
            "system_version": ["version_4_0"],
            "hydrological_model": ["lisflood"],
            "product_type": ["consolidated"],
            "variable": [VARIABLE],
            "timespan": ["time_mean"],
            "year": years,
            "month": months,
            "day": days,
            "area": AREA,
            "data_format": "netcdf",
            "download_format": "unarchived",
        },
        str(target),
    ).download()


def to_monthly(nc_path: pathlib.Path, out_csv: pathlib.Path) -> pd.DataFrame:
    ds = xr.open_dataset(nc_path)
    var = VARIABLE
    if var not in ds:
        var = [v for v in ds.data_vars if "discharge" in v.lower()][0]

    # Collapse the small requested box to its mean cell; with a ~7 km box this
    # stays on the main channel rather than mixing in floodplain cells.
    series = ds[var].mean(dim=[d for d in ("latitude", "longitude") if d in ds[var].dims])
    daily = series.to_pandas()
    daily.index = pd.to_datetime(daily.index)
    daily = daily.sort_index()

    monthly = daily.resample("MS").mean().to_frame("discharge_m3s")
    monthly["year"] = monthly.index.year
    monthly["month"] = monthly.index.month
    monthly.to_csv(out_csv, date_format="%Y-%m-%d")

    print(f"daily:   {len(daily)} points, {daily.index.min().date()} to {daily.index.max().date()}")
    print(f"monthly: {len(monthly)} points -> {out_csv}")
    print(f"range:   {monthly['discharge_m3s'].min():.0f} to {monthly['discharge_m3s'].max():.0f} m3/s")
    print("\nmean by calendar month:")
    print(monthly.groupby("month")["discharge_m3s"].mean().round(0).to_string())
    return monthly


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--start-year", type=int, default=1979)
    ap.add_argument("--end-year", type=int, default=2025)
    args = ap.parse_args()

    RAW.mkdir(parents=True, exist_ok=True)
    PROCESSED.mkdir(parents=True, exist_ok=True)
    nc_path = RAW / "glofas_kratie_daily.nc"

    if nc_path.exists():
        print(f"reusing existing download: {nc_path}")
    else:
        print(f"requesting {DATASET} {args.start_year}-{args.end_year} for area {AREA}")
        download(args.start_year, args.end_year, nc_path)

    to_monthly(nc_path, PROCESSED / "glofas_kratie_monthly.csv")
    print(f"\nfinished {dt.datetime.now():%Y-%m-%d %H:%M}")


if __name__ == "__main__":
    main()
