# AGENTS.md

## Repository shape

- TSA301 group project forecasting monthly Mekong discharge at Kratie with SARIMA. Canonical executable code is `src/fetch_glofas_openmeteo.py`, `notebooks/project/01`–`06`, and the standalone Streamlit app in `app/`; there is no package, test suite, linter, or CI.
- Ignore the top-level `figures/` directory (placeholder `.gitkeep` only); the real figures are in `results/figures/`.
- Notebooks find the repo root by walking up for `requirements.txt` and `notebooks/`; run Jupyter and shell commands from the repo root.
- Only the Open-Meteo GloFAS v4 retrieval and notebooks `01`–`06` are canonical. Earlier draft/Copernicus extraction material was removed; do not reintroduce it.

## Commands and verification

- Install: `python -m pip install -r requirements.txt` (root requirements are unpinned; recorded environment Python 3.14 / statsmodels 0.15.0 is in `README.md`).
- Run the app (has its own unpinned `app/requirements.txt`; run from repo root): `python -m pip install -r app/requirements.txt`, then `streamlit run app/app.py`. It only reads committed data/results/figures and refits the frozen SARIMA spec live; `app/config.py` resolves paths from the repo root; views are Streamlit pages using bare `import config`/`data_loader`, so launch through Streamlit rather than plain `python`.
- Refresh data only when intentionally updating the vintage: `python src/fetch_glofas_openmeteo.py`. It uses the Open-Meteo Flood API without credentials, runs to `date.today()`, asserts returned cell `12.525°N, 105.975°E` (request `12.52, 105.96`), and **overwrites the tracked** `data/raw/kratie_glofas_daily_openmeteo.json` and `data/processed/kratie_glofas_monthly.csv`. Committed vintage: fetched 2026-12-21, 10,947 usable daily days.
- Rerun notebooks sequentially from the repo root after any upstream change, e.g. `jupyter nbconvert --to notebook --execute --inplace notebooks/project/05_model_evaluation.ipynb`. Notebook 05 takes roughly 2–3 minutes for the 108-origin backtest. Verification means executing all six in order and confirming no error outputs plus synced outputs.
- Notebooks communicate through tracked files in `data/processed/`: 02 writes `model_train.csv`, `model_validation.csv`, `split_record.json`; 03 writes `val_predictions_baseline.csv`; 04 writes `val_predictions.csv`; 05 writes `results/model_comparison.csv` and `data/processed/backtest_errors.csv`; 06 writes `results/forecasts.csv`. Rerun every downstream notebook after changing an upstream one.
- `docs/presentation.pdf` is a manual export of `presentation/TSA301-M1-G5-MekongFlow_Slides.pptx` (26 slides), with no build script. After PPTX edits, re-export with LibreOffice (`libreoffice --headless --convert-to pdf --outdir <tempdir> presentation/TSA301-M1-G5-MekongFlow_Slides.pptx`) and copy the PDF to `docs/presentation.pdf`.
- All 12 current figures are embedded both in `README.md` and in the PPTX (main slides and appendix); `docs/report.pdf` (14 pages) embeds eight current figures, the frozen results and two appendix pages: the Streamlit web app and tool stack, and sensitivity checks. If a figure changes, rerun its notebook, update the README/PPTX embedded image, re-export the presentation PDF and update `docs/report.pdf`; if values change, sync `results/model_comparison.csv`, `results/forecasts.csv`, `README.md`, `results/README.md`, `docs/report.pdf`, `presentation/Speaker_Script.md`, and the slides/notes together.

## Analysis invariants

- Single source series: `data/processed/kratie_glofas_monthly.csv`, the Open-Meteo GloFAS v4 read at cell `12.525°N, 105.975°E`. Every notebook prints the source filename; keep that.
- Leakage protocol is fixed: 01 explores only 1997-01 to 2023-12; 02–04 load data only through 2025-12; 05 scores the frozen selection once on complete 2026 months; 06 refits the frozen model on all complete months to the origin. Do not retune orders/settings on 2026 data or change `results/model_selection_freeze.md` (notebook 05 asserts it contains `SARIMA(1,0,0)(0,1,2)`, `Seasonal`, `Complete months rule`, `No tuning rule`).
- A month is "complete" only when the raw daily JSON has every calendar day of that month, not merely because a monthly row exists. On the 2026-12-21 vintage: 360 monthly rows, 359 complete months (through 2026-11); `2026-12` has 21 of 31 days and is excluded from test scoring and the final fit.
- Date assumptions are hardcoded: notebook 05 asserts 11 complete test months and partial months `['2026-12']`; notebook 06 asserts origin `2026-11`, 359 fitted months, a 13-step path starting `2026-12`, and 2027 horizon steps 2–13. Refreshing after 2026-12 requires editing those assertions/ranges before rerunning 05–06 and syncing all reported outputs.
- Git tracking: the raw daily JSON, all `data/processed/` outputs, results CSVs, the 12 figures negated in `.gitignore`, notebooks, docs, slides and PDF are tracked. Only `.venv/`, caches and non-negated generated figures are ignored. Rerunning notebooks/data intentionally modifies tracked output files; do not blindly revert them.
