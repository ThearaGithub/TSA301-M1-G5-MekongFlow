# Independent project checkpoints
## Registration — Due 17 Dec (ungraded)
- [ ] Preferred and alternative topics, sources and categories registered; no duplicate
- [ ] Category limit checked (maximum two groups); substantially identical dataset/target/objective combinations excluded
- [ ] Status recorded; first suitable proposal gets priority; target approval 18 Dec
- [ ] Preliminary data checks and setup may continue while pending; do not finalize topic or model until approved; flag pending status in A3.1

## A3.1 — Due 21 Dec (5%)
Work in `notebooks/project/01_data_exploration.ipynb`.
- [ ] Real-world decision, target, units, frequency and forecast horizon
- [ ] Data source, access/licence, date range, observation count, missing values, duplicate timestamps and gaps
- [ ] Reserve final test dates before target-pattern exploration for model selection; use training data for modelling EDA
- [ ] Initial time plot with labelled axes/units and interpretation; suitable dataset justification
- [ ] GitHub README, proposal, team roles, contribution log and data documentation

## A3.2 — Due 25 Dec (5%)
Complete project notebooks 02–04.
- [ ] Chronological train/validation/test split with dates; test kept untouched
- [ ] Naive or seasonal naive baseline appropriate to horizon
- [ ] At least one additional previously learned model (e.g. SES, AR or MA), justified
- [ ] Comparable preliminary validation predictions, MAE/RMSE and plot
- [ ] Runnable notebook and dependency information; meaningful commits and contribution log

Submit the repository link via the lecturer-announced channel; grant lecturer access. Advanced models are not required at this stage.

## A3.3 — Due 30 Dec (5%)
Complete project notebook 05.
- [ ] Forecast origins, horizon, timestamp alignment and observation availability documented consistently for all models
- [ ] Preprocessing and model selection use training/validation only; no test-based tuning
- [ ] Freeze model selection and evaluation protocol before held-out test evaluation; report final test results without repeatedly tuning on them
- [ ] MAE and RMSE, comparison table, plots, residual/error checks as appropriate, limitations and decision-use interpretation
- [ ] Update team contributions and record checkpoint commit/tag

## A4.1 / A4.2 — Due 4 Jan 2027 (20% + 10%)
Complete project notebook 06 and verify the entire project workflow.
- [ ] Complete README, data provenance/retrieval, notebooks, dependency versions and run order
- [ ] `results/model_comparison.csv`, `results/forecasts.csv` and labelled plots in `results/figures/`
- [ ] Forecast dates, units, intended decision, uncertainty and limitations explained
- [ ] `docs/presentation.pdf` and contribution evidence; every member prepared for individual defence
- [ ] AI assistance, external code and data acknowledged; optional deployment is ungraded
- [ ] Repository accessible; checkpoint commit/tag recorded; each member ready to demonstrate work

For **each** checkpoint, submit the repository link with a dated commit or tag via the lecturer-announced channel. The registration is ungraded. See `assessment_rubrics.md` for the existing criteria and five performance levels.
