# Data documentation

This project uses permitted open data only. No restricted data, credentials or personal information are committed. The raw daily API response (`raw/kratie_glofas_daily_openmeteo.json`), the final processed monthly series (`processed/kratie_glofas_monthly.csv`) and the notebook intermediate outputs in `processed/` are committed for inspection and reproducibility. Any user can also rebuild them from the source with the script in `src/` and notebooks `01`–`06` (see "Retrieval steps" below).

## Dataset record

- **Dataset title / provider / source URL / access date:**
  - GloFAS v4.0 reanalysis (Copernicus Emergency Management Service; DOI 10.24381/cds.a4fdd6b9), accessed through the Open-Meteo Flood API (`https://flood-api.open-meteo.com/v1/flood`). First accessed 2026-12-11 and refreshed 2026-12-21 to include the latest daily values.
  - Observed validation source (pending access): MRC Data Portal, Kratie discharge station 014901, https://portal.mrcmekong.org.
- **Licence or permission and retrieval steps:**
  - Open-Meteo Flood API: free non-commercial use with attribution; no account or API key is needed. Retrieval: `python src/fetch_glofas_openmeteo.py` (the request end date is the run date). The API serves the GloFAS v4 field with the grid-cell coordinates returned in each response.
  - GloFAS data are attributed to the Copernicus Emergency Management Service.
- **Geographical coordinates:**
  - Selected cell: **12.525°N, 105.975°E** (GloFAS 0.05° grid, about 5.5 km), returned for request point 12.52°N, 105.96°E. The API documents that the returned coordinates are the cell centre on a 0.05° grid, and the script asserts the returned cell.
  - The cell covers the Mekong main channel and floodplain beside Kratie town and is the highest-water cell that carries main-stem flow: about 22 % visible water after excluding OSM island and sandbar holes, with mean modelled discharge ≈12,230 m³/s over 1997–2026. Cells directly east of the town centre return near-zero modelled discharge (under 1 % of main-stem flow) and are not used. See `results/figures/fig_00_kratie_cell_map.png`.
- **Time range / expected frequency / observation count:**
  - Raw daily request: 1984-01-01 to the run date; the API returns nulls before 1997, so the usable daily record is 1997-01-01 to 2026-12-21 (10,947 days) on the 2026-12-21 refresh.
  - Processed monthly series: 360 rows, 1997-01 to 2026-12, monthly frequency (month-start index). **359 months are complete** (1997-01 to 2026-11); December 2026 has 21 of 31 daily values and is marked incomplete. The incomplete month is kept in the CSV so the notebook can detect it from the raw daily record, and it is excluded from the final fit and from test scoring.
  - Development sample used in A3.1 and notebooks 02–04: 1997-01 to 2025-12 (348 months, 29 seasonal cycles).
- **Column definitions and units:**
  - `date` (or index): first day of the month, `YYYY-MM-DD`.
  - `discharge_m3s`: monthly mean river discharge in m³/s (mean of the daily values in that month).
  - `year`, `month`: calendar year and month number (in the processed CSV).
- **Primary forecasting target and horizon:** monthly mean river discharge at Kratie (m³/s), 12 months ahead.
- **Duplicate timestamps, missing periods/values, unusual values and planned handling:**
  - Monthly checks: 0 duplicate months, 0 missing months, 0 missing values; each monthly value equals the mean of the daily values (maximum absolute difference below 1e-9 m³/s; exact on the 2026-12-21 refresh).
  - Values before 1997 are API nulls and are excluded, not imputed.
  - No outlier is removed or fabricated. The series is strongly right-skewed in the flood season; this is a real feature of the monsoon, not an error.
  - Caveat: low-flow magnitudes are lower than gauged Kratie dry-season flows (e.g. 297 m³/s in April 2024 against a normal dry-season flow above 1,000 m³/s). Absolute dry-season values are treated as modelled, not gauged.
- **Suitability for training, validation and test; seasonal cycles if relevant:**
  - 348 development months give 29 seasonal cycles, enough to estimate 12-month seasonality.
  - Training 1997-01 to 2023-12 (324 months, 27 cycles); validation 2024-01 to 2025-12 (24 months); final test 2026-01 to 2026-12 (12 months), held out until the model selection was frozen.
  - Final fit (notebook 06): 1997-01 to 2026-11 (359 complete months) for the 2027 forecast.
- **Reserved test dates and complete-months rule:** 2026-01-01 to 2026-12-31. A test month enters the score only when its raw daily record covers every calendar day of that month. On 2026-12-21 the complete test months are 2026-01 to 2026-11 (11 months); 2026-12 is excluded as incomplete. Exploratory plots use the training period only.

## Files

- `raw/`: downloaded source data. `kratie_glofas_daily_openmeteo.json` is the raw daily API response and is committed to Git.
- `processed/`: all files are committed to Git for inspection. `kratie_glofas_monthly.csv` is the monthly series (also rebuilt by the script). Notebook 02 writes `model_train.csv`, `model_validation.csv` and `split_record.json` (prepared development partitions); notebooks 03–05 write `val_predictions_baseline.csv`, `val_predictions.csv` and `backtest_errors.csv` (intermediate outputs).

## Retrieval steps

```bash
pip install -r requirements.txt
python src/fetch_glofas_openmeteo.py   # Open-Meteo Flood API, no account, run to today
```

## Data vintage note

Because the script requests data up to the run date, the monthly series grows by one row each month. Notebooks 01 and 02–04 use fixed date boundaries (training ≤ 2023-12, validation 2024-01 to 2025-12) and do not read 2026 values before notebook 05. Notebooks 05 and 06 use the raw daily record to decide which months are complete, so they handle a partial final month without manual edits. Re-running the script and notebook 06 after 1 January 2027 moves the final forecast origin to 2026-12.

Generated from the TSA301 Project Scaffold v9 `data/README.md` template.
