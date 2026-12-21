# AGENTS.md

## Repository shape

- TSA301 group project forecasting monthly Mekong discharge at Kratie with SARIMA. Executable code is only `src/fetch_glofas_openmeteo.py` and the six notebooks in `notebooks/project/01`–`06`; there is no package, test suite, linter, or CI.
- `notebooks/project/01`–`06` are canonical and must run in order from the repo root. The earlier working draft notebook has been removed; do not reintroduce old Copernicus extraction material.
- Notebooks find the repo root themselves by walking up for `requirements.txt` and `notebooks/`. Run Jupyter or shell commands from the repo root.
- `docs/presentation.pdf` is a manual export of `presentation/TSA301-M1-G5-MekongFlow_Slides.pptx`; there is no build script, so update both together if slides change.

## Commands and verification

- Install: `python -m pip install -r requirements.txt`.
- Refresh data: `python src/fetch_glofas_openmeteo.py` uses the Open-Meteo Flood API without credentials, fetches daily GloFAS v4 discharge for the verified cell 12.525°N, 105.975°E (request 12.52, 105.96) up to today, and overwrites the committed `data/raw/kratie_glofas_daily_openmeteo.json` and `data/processed/kratie_glofas_monthly.csv`.
- Execute notebooks sequentially, e.g. `jupyter nbconvert --to notebook --execute --inplace notebooks/project/05_model_evaluation.ipynb`. Each notebook asserts alignment and data checks; notebook 05 takes about 3 minutes because of the 108-origin backtest.
- Notebooks communicate through ignored files in `data/processed/`: 02 writes `model_train.csv`, `model_validation.csv`, `split_record.json`; 03 writes `val_predictions_baseline.csv`; 04 writes `val_predictions.csv`; 05 writes `model_comparison.csv` and `backtest_errors.csv`; 06 writes `forecasts.csv`. Rerun all downstream notebooks after changing an upstream one.

## Analysis invariants

- There is one source series: `data/processed/kratie_glofas_monthly.csv`, the Open-Meteo read of GloFAS v4 at cell 12.525°N, 105.975°E. Keep printing the source file name.
- Leakage protocol is fixed: 01 explores only 1997-01 to 2023-12; 02–04 use data only through 2025-12; 05 evaluates the frozen selection once on 2026 complete months; 06 refits the frozen model on all complete months to the origin. Do not retune orders/settings on 2026 data or change the frozen selection in `results/model_selection_freeze.md`.
- A month is "complete" only when the raw daily JSON contains every calendar day of that month, not merely because a monthly row exists. As of 2026-12-21, `2026-12` has 21 of 31 days and is excluded from test scoring and the final fit.
- Date assumptions are hardcoded despite prose saying reruns adapt automatically: notebook 05 asserts 11 complete test months and `2026-12` as the partial month; notebook 06 asserts origin `2026-11`, 359 fitted months, and a `2026-12` path start. Refreshing data after 2026-12 requires editing those assertions/ranges before rerunning.
- Intermediate files in `data/processed/`, `.venv/`, and most `results/figures/*.png` are gitignored. The raw daily JSON, monthly CSV, and the specific figures negated in `.gitignore` (all figures embedded in README/slides, including `fig_00_kratie_cell_map.png`) are tracked. `agent.md` is intentionally empty; leave it empty.
