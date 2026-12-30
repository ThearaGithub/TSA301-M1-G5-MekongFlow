# Team contributions

Record actual contributions throughout the project. Link to commits, issues, notebooks or review evidence. Commit count alone is not proof of competence.

## Roles (agreed 11 Dec 2026)

| Member | GitHub | Role | Responsibility |
|---|---|---|---|
| Khann Udomvirak | Khannudomvirak | Team leader | Topic registration, proposal review, model selection review, presentation section on stationarity and models, communication with the lecturer |
| Khon Sotheara | ThearaGithub | Data and pipeline | Repository setup, data retrieval and checks, EDA notebook, modelling notebooks, results, README |
| Cheang Youpheng | Youpheng70 | Evaluation | Validation protocol review, backtest and residual evaluation, presentation section on holdout and backtest |
| Chea Sela | Zayn-Trippo | Interpretation | Final forecast interpretation, decision use and limitations, presentation section on forecast and decisions |

## Contribution log

| Date | Member | Task and outcome | Evidence link | Next step |
|---|---|---|---|---|
| 2026-12-11 | Khon Sotheara | Topic registered in the class sheet (approved 2026-12-17); repository created from the scaffold; data scripts for GloFAS Kratie extraction | Repository commits; registration sheet row G05 | Confirm teammate access |
| 2026-12-12 | Khon Sotheara | Data checks, EDA notebook (plots, STL, ADF/KPSS, ACF/PACF), model notebook (SARIMA, ETS, seasonal-naive baseline, backtest, residuals, 2026 forecast), presentation draft | `notebooks/project/01_data_exploration.ipynb`; commit `94aea00` | Restructure to Scaffold v9 layout |
| 2026-12-20 | Khon Sotheara | Project moved to Scaffold v9 layout (`docs/`, `results/`, `notebooks/project/`); proposal and data documentation completed; A3.1 notebook filled | Tag `a3.1` | Teammates review and confirm roles |
| 2026-12-20 | Khon Sotheara | Teammate GitHub usernames added to README and this log; three collaborator invitations sent with write access (`Khannudomvirak`, `Youpheng70`, `Zayn-Trippo`) | Commit `58fe8cc`; repository invitations list | Teammates accept invitations |
| 2026-12-20 | Khann Udomvirak | Proposal and registration approved by the lecturer (feedback recorded in `docs/project_proposal.md`) | Registration sheet approval column | Review A3.1 and A3.2 documents |
| 2026-12-21 | Khann Udomvirak | Clarified team access and invitation status in README, documented hardcoded date assertions for the 2027 refresh, and updated the A3.1 open-item status | Commits `b0f4d48`, `998f508`, `2a033c4` | Review A3.1/A3.2 and prepare defence |
| 2026-12-20 | Khon Sotheara | Open-Meteo GloFAS series refreshed to 2026-12-20 (359 complete months to 2026-11); A3.2 notebooks completed and executed: preparation and split, seasonal-naive/random-walk baseline, ETS(A,N,A) and SARIMA(1,0,0)(0,1,2)₁₂, validation comparison | Commits `cb5dde0`; tag `a3.2`; `notebooks/project/02`–`04` | Teammates review baseline and model code |
| 2026-12-20 | Khon Sotheara | A3.3 notebook completed and executed: aligned validation check, 108-origin backtest, residual diagnostics, frozen selection (`results/model_selection_freeze.md`), one held-out 2026 test on 11 complete months; `results/model_comparison.csv` written | Tag `a3.3`; `notebooks/project/05_model_evaluation.ipynb` | Teammates review evaluation evidence |
| 2026-12-20 | Khon Sotheara | A4.1 outputs completed and executed: final fit on 359 complete months, 2027 forecast and 95% intervals, `results/forecasts.csv`, final figure; slides and speaker script updated with the 2026 test and 2027 forecast, `docs/presentation.pdf` exported | Tag `a4.1`; `notebooks/project/06_final_forecast.ipynb`; `presentation/` | Teammates rehearse their sections |
| 2026-12-21 | Cheang Youpheng | Reviewed notebook 05 evaluation protocol: validation alignment checks (same origin 2023-12, 24 target months, identical actuals), 108-origin rolling backtest (targets end 2025-12, no test leakage, refit at every origin, orders fixed), residual diagnostics (Ljung-Box p = 0.883/0.227/0.430; Jarque-Bera rejects normality), frozen selection in `results/model_selection_freeze.md`, and the held-out 2026 test scored once on 11 complete months. Rebuilt the data and re-ran notebooks 01-06 locally: metrics and the 2027 forecasts reproduce; confirmed 2026-12 is excluded by the complete-months rule | Commit `eb26203` (this row); `notebooks/project/05_model_evaluation.ipynb`; `results/model_comparison.csv` | Rehearse slides 11–13 for the A4.2 defence |
| 2026-12-21 | Khon Sotheara | Verified the GloFAS grid cell at 12.525°N, 105.975°E against satellite imagery and OSM water fractions (~22% visible water; highest-water cell carrying main-stem flow); replaced the series, removed obsolete extraction scripts, rebuilt the data and re-ran notebooks 01–06; added `results/figures/fig_00_kratie_cell_map.png` to README and slides and re-exported `docs/presentation.pdf` | This commit; `src/fetch_glofas_openmeteo.py`; notebooks 01–06; `presentation/` | Review refreshed numbers and map before the A4.2 defence |
| 2026-12-21 | Chea Sela | Added `AGENTS.md` repository guidance for coding agents and created an empty `agent.md` placeholder (later removed as unnecessary) | Commits `eb5a4c8`, `0e1b635` | Review forecast interpretation, decision use and limitations; prepare defence |
| 2026-12-28 | Khon Sotheara | Added the standalone final report PDF, report/defence-preparation docs and links; verified all six notebooks reproduce in a clean copy and local/GitHub files match 1:1 | Commits `2692ef8`, `0765a2e`, `f7ddd6d`; `docs/report.pdf`; `docs/defence_prep.md` | Teammates review defence sections |
| 2026-12-29 | Khann Udomvirak | Built the standalone Streamlit web app in `app/` (six pages: Home, Data Explorer, EDA, Forecast, Model, About; live SARIMA refit; README section and AGENTS.md update) | Commit `ff71900`; `app/`; `README.md` | Demo the app in the team presentation |

Every member must understand the full workflow and be ready for the individual defence. Teammates: add your own rows with the date, what you did, the commit or file that shows it, and the next step. Do not add rows for work that was not done: the rubric checks your own verifiable contribution and your ability to explain the pipeline.

## Pending team actions

- [x] All three teammates accepted the GitHub invitations (Youpheng70 on 2026-12-21; Khannudomvirak and Zayn-Trippo confirmed 2026-12-28).
- [x] Each teammate has a verified contribution commit recorded in this log with evidence.
- [ ] Each member rehearses their part and is ready for the individual defence (A4.2).
- [ ] If the class requires the lecturer as a repository collaborator, invite the lecturer's GitHub account (the repository is public).
