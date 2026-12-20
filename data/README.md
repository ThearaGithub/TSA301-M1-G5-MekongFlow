# Data documentation

This project uses permitted open data only. No restricted data, credentials or personal information are committed. The processed monthly CSV is kept out of Git; any user can rebuild it from the source with the scripts in `src/` (see "Retrieval steps" below).

## Dataset record

- **Dataset title / provider / source URL / access date:**
  - Copernicus Emergency Management Service GloFAS v4.0 reanalysis — `cems-glofas-historical`, DOI 10.24381/cds.a4fdd6b9, https://ewds.climate.copernicus.eu/datasets/cems-glofas-historical. Accessed 2026-12-11 through the Open-Meteo Flood API (interim), refreshed 2026-12-20 to include the 2026 observations, and accessed directly through the Copernicus CDS API when the official extraction completes.
  - Observed validation source (pending access): MRC Data Portal, Kratie discharge station 014901, https://portal.mrcmekong.org.
- **Licence or permission and retrieval steps:**
  - Copernicus EWDS licence: free, attribution required, account and licence acceptance needed. Retrieval: `python src/fetch_glofas.py` (needs `~/.cdsapirc`, one year per request due to the Data Store cost limit).
  - Interim series: `python src/preview_glofas_openmeteo.py` (no account; Open-Meteo Flood API serving the same GloFAS v4 field; the request end date is the run date).
- **Geographical coordinates:**
  - Official registered extraction: main Mekong channel at Kratie, box 12.475–12.525°N, 106.025–106.050°E. The 1979 chunk confirms the box is on the main stem (1,037–63,110 m³/s; the two latitude cells are nearly identical).
  - Interim series cell: 12.525°N, 105.925°E, the neighbouring main-channel cell about 7 km west of Kratie town. The cell nearest the town coordinates (12.48°N, 106.02°E) is a small tributary carrying about 4 m³/s and is not used.
- **Time range / expected frequency / observation count:**
  - Raw daily request: 1984-01-01 to the run date; the API returns nulls before 1997, so the usable daily record is 1997-01-01 to 2026-12-20 (10,946 days) on the 2026-12-20 refresh.
  - Processed monthly series: 360 rows, 1997-01 to 2026-12, monthly frequency (month-start index). **359 months are complete** (1997-01 to 2026-11); December 2026 has 20 of 31 daily values and is marked incomplete. The incomplete month is kept in the CSV so the notebook can detect it from the raw daily record, and it is excluded from the final fit and from test scoring.
  - Development sample used in A3.1 and notebooks 02–04: 1997-01 to 2025-12 (348 months, 29 seasonal cycles).
  - Official Copernicus series, when available: 1979 to present, daily; aggregated to monthly means. It will replace the interim series without changes to the notebooks.
- **Column definitions and units:**
  - `date` (or index): first day of the month, `YYYY-MM-DD`.
  - `discharge_m3s`: monthly mean river discharge in m³/s (mean of the daily values in that month).
  - `year`, `month`: calendar year and month number (in the interim processed CSV).
- **Primary forecasting target and horizon:** monthly mean river discharge at Kratie (m³/s), 12 months ahead.
- **Duplicate timestamps, missing periods/values, unusual values and planned handling:**
  - Monthly checks: 0 duplicate months, 0 missing months, 0 missing values; each monthly value equals the mean of the daily values (maximum absolute difference below 1e-9 m³/s; exact on the 2026-12-20 refresh).
  - Values before 1997 are API nulls and are excluded, not imputed.
  - No outlier is removed or fabricated. The series is strongly right-skewed in the flood season; this is a real feature of the monsoon, not an error.
  - Caveat: low-flow magnitudes are lower than gauged Kratie dry-season flows (e.g. 302 m³/s in 2024 against a normal dry-season flow above 1,000 m³/s). Absolute dry-season values are treated as modelled, not gauged.
- **Suitability for training, validation and test; seasonal cycles if relevant:**
  - 348 development months give 29 seasonal cycles, enough to estimate 12-month seasonality.
  - Training 1997-01 to 2023-12 (324 months, 27 cycles); validation 2024-01 to 2025-12 (24 months); final test 2026-01 to 2026-12 (12 months), held out until the model selection was frozen.
  - Final fit (notebook 06): 1997-01 to 2026-11 (359 complete months) for the 2027 forecast.
- **Reserved test dates and complete-months rule:** 2026-01-01 to 2026-12-31. A test month enters the score only when its raw daily record covers every calendar day of that month. On 2026-12-20 the complete test months are 2026-01 to 2026-11 (11 months); 2026-12 is excluded as incomplete. Exploratory plots use the training period only.

## Files

- `raw/`: downloaded source data (ignored by Git). `kratie_glofas_daily_openmeteo.json` is the interim raw API response; `glofas_kratie_daily.nc` is the official extraction.
- `processed/`: `kratie_glofas_monthly.csv` (interim monthly series) and `glofas_kratie_monthly.csv` (official, takes priority when it exists). Both are ignored by Git and rebuilt by the scripts. Notebook 02 also writes `model_train.csv`, `model_validation.csv` and `split_record.json` (prepared development partitions, ignored by Git). Notebook 05 writes `backtest_errors.csv` (ignored by Git).

## Retrieval steps

```bash
pip install -r requirements.txt
python src/preview_glofas_openmeteo.py   # interim series, no account, run to today
python src/fetch_glofas.py               # official Copernicus extraction, needs ~/.cdsapirc
```

## Data vintage note

Because the interim script requests data up to the run date, the monthly series grows by one row each month. Notebooks 01 and 02–04 use fixed date boundaries (training ≤ 2023-12, validation 2024-01 to 2025-12) and do not read 2026 values before notebook 05. Notebooks 05 and 06 use the raw daily record to decide which months are complete, so they handle a partial final month without manual edits. Re-running the script and notebook 06 after 1 January 2027 moves the final forecast origin to 2026-12.

Generated from the TSA301 Project Scaffold v9 `data/README.md` template.
