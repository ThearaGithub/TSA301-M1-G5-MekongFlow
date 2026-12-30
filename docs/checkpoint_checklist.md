# Independent project checkpoints

Status as of 2026-12-28. Checked items are complete in the repository; open team items are listed at the end.

## Registration — Due 17 Dec (ungraded)
- [x] Preferred and alternative topics, sources and categories registered; no duplicate
- [x] Category limit checked (maximum two groups); substantially identical dataset/target/objective combinations excluded
- [x] Status recorded; first suitable proposal gets priority; target approval 18 Dec
- [x] Preliminary data checks and setup may continue while pending; do not finalize topic or model until approved; flag pending status in A3.1

## A3.1 — Due 21 Dec (5%)
Work in `notebooks/project/01_data_exploration.ipynb`.
- [x] Real-world decision, target, units, frequency and forecast horizon
- [x] Data source, access/licence, date range, observation count, missing values, duplicate timestamps and gaps
- [x] Reserve final test dates before target-pattern exploration for model selection; use training data for modelling EDA
- [x] Initial time plot with labelled axes/units and interpretation; suitable dataset justification
- [x] GitHub README, proposal, team roles, contribution log and data documentation
- Open: Khannudomvirak and Zayn-Trippo confirm their review rows; all invitations accepted (Youpheng70 on 2026-12-21; Khannudomvirak and Zayn-Trippo confirmed 2026-12-28). Lecturer access via the public link (or invite the lecturer's account if required).

## A3.2 — Due 25 Dec (5%)
Complete project notebooks 02–04.
- [x] Chronological train/validation/test split with dates; test kept untouched
- [x] Naive or seasonal naive baseline appropriate to horizon
- [x] At least one additional previously learned model (e.g. SES, AR or MA), justified
- [x] Comparable preliminary validation predictions, MAE/RMSE and plot
- [x] Runnable notebook and dependency information; meaningful commits and contribution log
- Evidence: tag `a3.2`; `notebooks/project/02_data_preparation.ipynb`, `03_baseline_forecasting.ipynb`, `04_model_implementation.ipynb`; `results/figures/fig_05_baseline_validation.png`, `fig_06_holdout_forecast.png`.

## A3.3 — Due 30 Dec (5%)
Complete project notebook 05.
- [x] Forecast origins, horizon, timestamp alignment and observation availability documented consistently for all models
- [x] Preprocessing and model selection use training/validation only; no test-based tuning
- [x] Freeze model selection and evaluation protocol before held-out test evaluation; report final test results without repeatedly tuning on them
- [x] MAE and RMSE, comparison table, plots, residual/error checks as appropriate, limitations and decision-use interpretation
- [x] Update team contributions and record checkpoint commit/tag
- Evidence: tag `a3.3`; `results/model_selection_freeze.md`; `results/model_comparison.csv`; `notebooks/project/05_model_evaluation.ipynb`.

## A4.1 / A4.2 — Due 4 Jan 2027 (20% + 10%)
Complete project notebook 06 and verify the entire project workflow.
- [x] Complete README, data provenance/retrieval, notebooks, dependency versions and run order
- [x] `results/model_comparison.csv`, `results/forecasts.csv` and labelled plots in `results/figures/`
- [x] Forecast dates, units, intended decision, uncertainty and limitations explained
- [x] `presentation/TSA301-M1-G5-MekongFlow_Slides.pptx`, `docs/report.pdf` and `docs/defence_prep.md` produced
- [ ] Every member's contribution evidence is recorded and every member is ready for individual defence
- [x] AI assistance, external code and data acknowledged; optional deployment is ungraded
- [x] Repository accessible; checkpoint commits/tags recorded; latest `main` is pushed
- Evidence: tags `a4.1`; `notebooks/project/06_final_forecast.ipynb`; `presentation/` updated 2026-12-21; `presentation/TSA301-M1-G5-MekongFlow_Slides.pptx`; `docs/report.pdf`; `docs/defence_prep.md`.
- Open: each member rehearses their section and is ready for the individual defence; contribution rows are updated with real teammate evidence.

For **each** checkpoint, submit the repository link with a dated commit or tag via the lecturer-announced channel. The registration is ungraded. See `assessment_rubrics.md` for the existing criteria and five performance levels.
