# AGENTS.md

## Repository shape

- TSA301 group project forecasting monthly Mekong discharge at Kratie with SARIMA. Executable code is only `src/` scripts and six notebooks in `notebooks/project/01`–`06`; there is no package, test suite, linter, or CI.
- `notebooks/project/01`–`06` are canonical and must run in order from the repo root. `notebooks/02_models_kratie.ipynb` is an older draft kept for the audit trail; do not edit it.
- Notebooks find the repo root themselves by walking up for `requirements.txt` and `notebooks/`. Run Jupyter or shell commands from the repo root.
- `docs/presentation.pdf` is a manual export of `presentation/TSA301-M1-G5-MekongFlow_Slides.pptx`; there is no build script, so update both together if slides change.

## Commands and verification

- Install: `python -m pip install -r requirements.txt`.
- Rebuild data (ignored by Git): `python src/preview_glofas_openmeteo.py` uses Open-Meteo without credentials and fetches up to today; `python src/fetch_glofas.py` uses Copernicus with `~/.cdsapirc`, downloads one-year chunks (cached/resumable), and its `glofas_kratie_monthly.csv` takes precedence when present.
- Execute notebooks sequentially, e.g. `jupyter nbconvert --to notebook --execute --inplace notebooks/project/05_model_evaluation.ipynb`. Each notebook asserts alignment and data checks; notebook 05 takes about 3 minutes because of the 108-origin backtest.
- Notebooks communicate through ignored files in `data/processed/`: 02 writes `model_train.csv`, `model_validation.csv`, `split_record.json`; 03 writes `val_predictions_baseline.csv`; 04 writes `val_predictions.csv`; 05 writes `model_comparison.csv` and `backtest_errors.csv`; 06 writes `forecasts.csv`. Rerun all downstream notebooks after changing an upstream one.

## Analysis invariants

- Source precedence is `data/processed/glofas_kratie_monthly.csv` (official) first, else `data/processed/kratie_glofas_monthly.csv` (interim). Follow the existing selection pattern and keep printing the chosen source file.
- Leakage protocol is fixed: 01 explores only 1997-01 to 2023-12; 02–04 use data only through 2025-12; 05 evaluates the frozen selection once on 2026 complete months; 06 refits the frozen model on all complete months to the origin. Do not retune orders/settings on 2026 data or edit `results/model_selection_freeze.md`.
- A month is "complete" only when the raw daily JSON contains every calendar day of that month, not merely because a monthly row exists. As of 2026-12-20, `2026-12` is incomplete and excluded from test scoring and the final fit.
- Date assumptions are hardcoded despite prose saying reruns adapt automatically: notebook 05 asserts 11 complete test months and `2026-12` as the partial month; notebook 06 asserts origin `2026-11`, 359 fitted months, and a `2026-12` path start. Refreshing data after 2026-12 requires editing those assertions/ranges before rerunning.
- `data/`, `.venv/`, and most `results/figures/*.png` are gitignored; only the specific figures negated in `.gitignore` (those embedded in README/slides) are tracked. `agent.md` is intentionally empty; leave it empty.
