"""Download the official Copernicus GloFAS river discharge series at Kratie.

Source: CEMS Early Warning Data Store, dataset "cems-glofas-historical"
        https://ewds.climate.copernicus.eu/datasets/cems-glofas-historical
        DOI 10.24381/cds.a4fdd6b9

Requirements
------------
1. Free account at https://ewds.climate.copernicus.eu
2. Licence accepted once at
   https://ewds.climate.copernicus.eu/datasets/cems-glofas-historical?tab=download#manage-licences
   (skipping this gives HTTP 403 "required licences not accepted").
3. Credentials in ~/.cdsapirc:
       url: https://ewds.climate.copernicus.eu/api
       key: <your key>
4. pip install cdsapi xarray netCDF4 pandas requests

Note on chunking
----------------
The Data Store enforces a per-request "cost limit"; asking for 47 years of
daily data at once returns 403 "Your request is too large". For a single-cell
box the ceiling is about ONE year per request, so the download is split into
one-year chunks, each cached on disk, so an interrupted run resumes where it
stopped.

Usage
-----
    python src/fetch_glofas.py                        # 1979 -> 2025
    python src/fetch_glofas.py --start-year 1997
    python src/fetch_glofas.py --chunk-years 2        # for a larger area box

Output
------
data/raw/glofas_kratie_daily.nc          merged gridded daily discharge
data/processed/glofas_kratie_monthly.csv monthly mean discharge
"""

from __future__ import annotations

import argparse
import datetime as dt
import pathlib
import time
from concurrent.futures import ThreadPoolExecutor, as_completed

import cdsapi
import pandas as pd
import xarray as xr

# Official GloFAS cell on the main Mekong channel at Kratie.
#
# The 1979 chunk downloaded with this area carries 1,037-63,110 m3/s and the
# two latitude cells (12.525 and 12.475 N) are nearly identical (mean about
# 13,660 m3/s), confirming that the box stays on the main stem. The area is a
# small box around the official grid cell (12.475-12.525 N, 106.025-106.050 E);
# averaging the two latitude cells is harmless because they carry essentially
# the same flow. Verify a cell this way before trusting a long extraction.
# Kept to one cell because the Data Store caps request cost at cells x timesteps.
AREA = [12.525, 106.025, 12.475, 106.050]  # N, W, S, E (numbers, not strings)
VARIABLE = "average_river_discharge_in_the_last_24_hours"

ROOT = pathlib.Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
CHUNKS = RAW / "chunks"
PROCESSED = ROOT / "data" / "processed"

DATASET = "cems-glofas-historical"


def retrieve_chunk(client: cdsapi.Client, years: list[str], target: pathlib.Path) -> None:
    result = client.retrieve(
        DATASET,
        {
            "system_version": ["version_4_0"],
            "hydrological_model": ["lisflood"],
            "product_type": ["consolidated"],
            "variable": [VARIABLE],
            "timespan": ["time_mean"],
            "year": years,
            "month": [f"{m:02d}" for m in range(1, 13)],
            "day": [f"{d:02d}" for d in range(1, 32)],
            "area": AREA,
            "data_format": "netcdf",
            "download_format": "unarchived",
        },
        str(target),
    )
    # Some cdsapi builds download straight to `target` and return the path as a
    # string; newer ones return a Result that still needs .download().
    if hasattr(result, "download"):
        result.download(str(target))


def _fetch_one(y0: int, y1: int, attempts: int = 4) -> str:
    """Download one chunk, retrying transient failures."""
    target = CHUNKS / f"glofas_kratie_{y0}_{y1}.nc"
    if target.exists() and target.stat().st_size > 0:
        return f"[skip] {y0}-{y1}"

    last: Exception | None = None
    for attempt in range(1, attempts + 1):
        print(f"[get ] {y0}-{y1} (attempt {attempt})", flush=True)
        try:
            retrieve_chunk(cdsapi.Client(quiet=True), [str(y) for y in range(y0, y1 + 1)], target)
            return f"[done] {y0}-{y1}"
        except Exception as exc:  # transient rejections and queue limits
            last = exc
            print(f"[retry] {y0}-{y1}: {type(exc).__name__} {str(exc).splitlines()[0][:80]}", flush=True)
            if target.exists() and target.stat().st_size == 0:
                target.unlink()
            time.sleep(20 * attempt)
    raise RuntimeError(f"{y0}-{y1} failed after {attempts} attempts: {last}")


def download_all(
    start_year: int, end_year: int, chunk_years: int, workers: int, max_new: int | None
) -> pathlib.Path:
    CHUNKS.mkdir(parents=True, exist_ok=True)
    jobs = [
        (y0, min(y0 + chunk_years - 1, end_year))
        for y0 in range(start_year, end_year + 1, chunk_years)
    ]

    if workers <= 1:
        # Sequential path, with an optional cap on newly fetched chunks per run
        # so the job can be driven in bounded batches from a foreground shell.
        done = 0
        for y0, y1 in jobs:
            existed = (CHUNKS / f"glofas_kratie_{y0}_{y1}.nc").exists()
            print(_fetch_one(y0, y1), flush=True)
            if not existed:
                done += 1
                if max_new and done >= max_new and (y0, y1) != jobs[-1]:
                    print(f"[stop] batch limit reached ({done} new chunks)", flush=True)
                    break
    else:
        with ThreadPoolExecutor(max_workers=workers) as pool:
            futures = {pool.submit(_fetch_one, y0, y1): (y0, y1) for y0, y1 in jobs}
            for fut in as_completed(futures):
                y0, y1 = futures[fut]
                try:
                    print(fut.result(), flush=True)
                except Exception as exc:
                    print(f"[FAIL] {y0}-{y1}: {type(exc).__name__}: {exc}", flush=True)

    parts = sorted(CHUNKS.glob("glofas_kratie_*.nc"))
    if not parts:
        raise SystemExit("no chunk files were downloaded")

    expected = len(jobs)
    if len(parts) < expected:
        print(f"\n[incomplete] {len(parts)}/{expected} chunks on disk; run again to resume")
        raise SystemExit(2)

    merged = xr.open_mfdataset(parts, combine="by_coords")
    merged_path = RAW / "glofas_kratie_daily.nc"
    merged.to_netcdf(merged_path)
    print(f"merged {len(parts)} chunks -> {merged_path}")
    return merged_path


def to_monthly(nc_path: pathlib.Path, out_csv: pathlib.Path) -> pd.DataFrame:
    ds = xr.open_dataset(nc_path)
    # Copernicus writes the discharge as `avg_dis` on a `valid_time` axis, not
    # under the request's long variable name.
    if VARIABLE in ds:
        var = VARIABLE
    elif "avg_dis" in ds:
        var = "avg_dis"
    else:
        var = list(ds.data_vars)[0]

    # Collapse the ~7 km box to its mean cell; it stays on the main channel
    # rather than mixing in floodplain cells.
    field = ds[var]
    if "time" not in field.dims and "valid_time" in field.dims:
        field = field.rename({"valid_time": "time"})
    spare = [d for d in field.dims if d not in ("time", "latitude", "longitude")]
    if spare:
        field = field.isel({d: 0 for d in spare}, drop=True)
    spatial = [d for d in field.dims if d in ("latitude", "longitude")]
    if spatial:
        field = field.mean(dim=spatial)

    daily = field.to_pandas()
    daily.index = pd.to_datetime(daily.index)
    daily = pd.Series(daily.values, index=daily.index).sort_index()
    daily = daily[~daily.index.duplicated(keep="last")]

    monthly = daily.resample("MS").mean().to_frame("discharge_m3s")
    monthly["year"] = monthly.index.year
    monthly["month"] = monthly.index.month
    monthly.to_csv(out_csv, date_format="%Y-%m-%d")

    print(f"\ndaily:   {len(daily)} points, {daily.index.min().date()} to {daily.index.max().date()}")
    print(f"monthly: {len(monthly)} points -> {out_csv}")
    print(f"range:   {monthly['discharge_m3s'].min():.0f} to {monthly['discharge_m3s'].max():.0f} m3/s")
    print("\nmean by calendar month:")
    print(monthly.groupby("month")["discharge_m3s"].mean().round(0).to_string())
    return monthly


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--start-year", type=int, default=1979)
    ap.add_argument("--end-year", type=int, default=2025)
    ap.add_argument("--chunk-years", type=int, default=1)
    ap.add_argument("--workers", type=int, default=1)
    ap.add_argument("--max-chunks", type=int, default=None,
                    help="stop after this many newly downloaded chunks")
    args = ap.parse_args()

    RAW.mkdir(parents=True, exist_ok=True)
    PROCESSED.mkdir(parents=True, exist_ok=True)
    nc_path = RAW / "glofas_kratie_daily.nc"

    if not nc_path.exists():
        print(f"requesting {DATASET} {args.start_year}-{args.end_year}, area {AREA}")
        nc_path = download_all(
            args.start_year, args.end_year, args.chunk_years, args.workers, args.max_chunks
        )
    else:
        print(f"reusing existing download: {nc_path}")

    to_monthly(nc_path, PROCESSED / "glofas_kratie_monthly.csv")
    print(f"\nfinished {dt.datetime.now():%Y-%m-%d %H:%M}")


if __name__ == "__main__":
    main()
