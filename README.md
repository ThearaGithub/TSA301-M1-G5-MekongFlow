# TSA301-M1-G5-MekongFlow

<p align="center">
<img src="docs/logos/tech/python.png" height="48" alt="Python" title="Python">
<img src="docs/logos/tech/pandas.png" height="48" alt="pandas" title="pandas">
<img src="docs/logos/tech/numpy.png" height="48" alt="NumPy" title="NumPy">
<img src="docs/logos/tech/scipy.png" height="48" alt="SciPy" title="SciPy">
<img src="docs/logos/tech/statsmodels.png" height="48" alt="statsmodels" title="statsmodels">
<img src="docs/logos/tech/matplotlib.png" height="38" alt="matplotlib" title="matplotlib">
<img src="docs/logos/tech/jupyter.png" height="48" alt="Jupyter" title="Jupyter">
<img src="docs/logos/tech/streamlit.png" height="48" alt="Streamlit" title="Streamlit">
<img src="docs/logos/tech/github.png" height="48" alt="GitHub" title="GitHub">
</p>

Final project for TSA301 Time Series Analysis, Module 1

**Group G05** — **Topic status: Approved** (lecturer feedback recorded in [docs/project_proposal.md](docs/project_proposal.md))

## Project overview

**Forecasting monthly Mekong River discharge at Kratie, Cambodia, with SARIMA and exponential smoothing against a seasonal-naïve baseline.**

- **Intended decision:** flood-season preparedness, reservoir and dam release scheduling, and irrigation/fisheries planning along the Mekong and the Tonle Sap flood pulse.
- **Intended user:** river and flood planners, reservoir operators, and irrigation and fisheries planners.
- **Objective:** forecast monthly mean discharge 12 months ahead and compare the models against a seasonal-naïve baseline, so the value of each model over a naive reference is explicit and testable.

## Team

| Name | GitHub username | Primary responsibility |
|---|---|---|
| Khann Udomvirak | Khannudomvirak | Team leader; registration, proposal and model-selection review; Streamlit web app; presentation: stationarity and models |
| Khon Sotheara | ThearaGithub | Data retrieval and checks, EDA, modelling notebooks 01–06, results, README and report compilation |
| Cheang Youpheng | Youpheng70 | Evaluation protocol, backtest and residual review; presentation: holdout and backtest |
| Chea Sela | Zayn-Trippo | Forecast interpretation, decision use and limitations; repository guidance (AGENTS.md); presentation: forecast and decisions |

Contribution log: [docs/team_contributions.md](docs/team_contributions.md). All three teammates have accepted the collaborator invitations (Youpheng70 on 2026-12-21; Khannudomvirak and Zayn-Trippo confirmed 2026-12-28). The log records only work that was actually done; each member adds their own evidence.

## AI declarations

One signed declaration per member, all dated 30 December 2026, each listing OpenCode (coding agent) and AI chat tools:

- [Khon Sotheara](declarations/TSA301_AI_Declaration_G05_Khon_Sotheara.pdf)
- [Khann Udomvirak](declarations/TSA301_AI_Declaration_G05_Khann_Udomvirak.pdf)
- [Cheang Youpheng](declarations/TSA301_AI_Declaration_G05_Cheang_Youpheng.pdf)
- [Chea Sela](declarations/TSA301_AI_Declaration_G05_Chea_Sela.pdf)

## Data and forecasting task

- **Source, licence and access date:** GloFAS v4.0 reanalysis (Copernicus Emergency Management Service; DOI 10.24381/cds.a4fdd6b9), accessed through the Open-Meteo Flood API (free, no account, attribution required), first accessed 2026-12-11 and refreshed 2026-12-21 to include the latest daily values. Observed validation source (pending access): MRC Data Portal, Kratie station 014901, https://portal.mrcmekong.org (paid request, USD 2.50).
- **Geographical coordinates:** GloFAS grid cell at **12.525°N, 105.975°E** (0.05° cell, about 5.5 km; requested at 12.52°N, 105.96°E, which snaps to this cell centre). The cell covers the Mekong main channel and floodplain beside Kratie town and is the highest-water cell that carries main-stem flow: about 22 % visible water after excluding islands and sandbars, with mean modelled discharge ≈12,230 m³/s over 1997–2026. Cells east of the town centre return near-zero modelled discharge (under 1 % of main-stem flow) and are not used.
- **Time index, units and frequency:** month-start index (`YYYY-MM-01`), discharge in m³/s, monthly means of daily values.
- **Target variable:** monthly mean river discharge (m³/s).
- **Forecast horizon (number of periods):** 12 months, one full monsoon cycle.
- **Data quality and limitations:** the refreshed daily record covers 1997-01-01 to 2026-12-21 (10,947 days, no nulls); the monthly series has 360 rows (1997-01 to 2026-12), with 359 complete months (1997-01 to 2026-11) because December 2026 is incomplete on the forecast date (21 of 31 days). Development sample for exploration and model selection: 348 months, 1997-01 to 2025-12 (29 seasonal cycles), no gaps or duplicate months. Each monthly value equals the mean of its daily values (exact to floating-point precision; maximum absolute difference below 1e-9 m³/s). Low-flow magnitudes are lower than gauged Kratie dry-season flows (297 m³/s in April 2024 against a normal dry-season flow above 1,000 m³/s), so absolute dry-season values are treated as modelled, not gauged. Full record: [data/README.md](data/README.md).

### Selected GloFAS cell at Kratie

![Selected GloFAS grid cell at Kratie](results/figures/fig_00_kratie_cell_map.png)

*Green box: selected GloFAS grid cell 12.525°N, 105.975°E (0.05°, about 5.5 km), containing the main river channel and floodplain beside Kratie town. About 22 % of the cell is visible water; mean modelled discharge ≈12,230 m³/s (1997–2026). Imagery © Esri, Maxar, Earthstar Geographics; GloFAS v4 via Open-Meteo.*

### Provenance of the series used

The series is the Open-Meteo Flood API read of the GloFAS v4 reanalysis field, which returns the grid cell centred at 12.525°N, 105.975°E for the request point 12.52°N, 105.96°E. Daily values cover 1997-01 onward; the API returns nulls before 1997, so the usable record starts in 1997. `src/fetch_glofas_openmeteo.py` writes the raw daily API response to `data/raw/kratie_glofas_daily_openmeteo.json` and the monthly means to `data/processed/kratie_glofas_monthly.csv`. Every notebook reads that same monthly file and prints its name.

Alternative topic (registered with the lecturer, not the main analysis): forecasting monthly Tonle Sap Lake water level from satellite altimetry ([DAHITI, lake 103](https://dahiti.dgfi.tum.de/en/103/)).

## Methodology

1. **Exploratory analysis (notebook 01, training period 1997-01 to 2023-12 only):** time plot, annual means and extremes, monthly climatology and distribution, STL decomposition, ADF/KPSS stationarity tests, ACF/PACF. Findings: seasonality dominates (seasonal strength 0.880, trend strength 0.055); no persistent trend; seasonal differencing needed.
2. **Data preparation and leakage safeguards (notebook 02):** chronological split — training 1997-01 to 2023-12 (324 months), validation 2024-01 to 2025-12 (24 months), final test 2026-01 to 2026-12 (12 months, held out). Notebooks 02–04 load no month after 2025-12. Preparation is minimal: no missing values, no duplicates, no imputation, no transformation, outliers kept.
3. **Forecast protocol:** one fixed multi-step forecast from the origin (2023-12 for validation), using only data up to the origin; performance measured against the same information for every model.
4. **Baseline (notebook 03):** seasonal naïve (lag 12), with a random walk as a secondary reference.
5. **Candidate models (notebook 04):** ETS(A,N,A) and SARIMA(p,d,q)(P,1,Q)₁₂ with orders justified from ACF/PACF and training-only AICc (D = 1, no trend). Selected training orders: SARIMA(1,0,0)(0,1,2)₁₂ and ETS(A,N,A).
6. **Validation and frozen test (notebook 05):** 24-month validation comparison, rolling-origin backtest (108 monthly origins 2016-01 to 2024-12, 12-month horizon, refit at every origin) with MAE, RMSE, MASE and bias, residual diagnostics (Ljung-Box, Jarque-Bera), then selection frozen in [results/model_selection_freeze.md](results/model_selection_freeze.md) and evaluated once on the held-out 2026 test using only complete months determined from the raw daily record (2026-01 to 2026-11 on 2026-12-21; December excluded as incomplete).
7. **Final forecast (notebook 06):** the frozen specification refitted on all 359 complete months to 2026-11 (origin 2026-11) and used to forecast the 12 calendar months of 2027 with 95 % intervals truncated at zero.

## Results

All models are scored on identical origins, target months and units (m³/s) under one protocol; metrics are in `results/model_comparison.csv`.

| Model | Validation MAE / RMSE (2024–2025) | Backtest MAE / RMSE (108 origins) | Held-out test MAE / RMSE (2026-01 to 2026-11) |
|---|---|---|---|
| SARIMA(1,0,0)(0,1,2)₁₂ | **2,352 / 3,506** | **3,253 / 5,274** | **3,715 / 5,085** |
| ETS(A,N,A) | 2,756 / 3,904 | 3,749 / 5,541 | 5,024 / 5,452 |
| Seasonal naïve (lag 12) | 2,911 / 4,341 | 3,813 / 6,401 | 4,891 / 6,737 |
| Random walk | 11,237 / 15,986 | 12,946 / 17,303 | 10,589 / 16,415 |

- **SARIMA is the best of the four models in every evaluation.** Against the seasonal-naïve baseline it lowers MAE by 19 % on validation, 15 % over the 108-origin backtest, and 24 % on the held-out 2026 test.
- **Residual checks (training fit):** Ljung-Box p = 0.883 (lag 12), 0.227 (24), 0.430 (36): no evidence of remaining linear autocorrelation. Jarque-Bera rejects normality (p ≈ 3e-70); residuals are right-skewed (0.83) with excess kurtosis 4.67, so Gaussian 95 % intervals are a minimum uncertainty band.
- **Held-out 2026 test was harder than validation.** Test MASE is 1.15 for SARIMA (validation 0.72). The ranking held, but 2026 had a very strong flood peak (August 39,395 and September 41,115 m³/s against SARIMA forecasts of 29,632 and 33,532): the model under-predicted the peak and over-predicted the falling months (bias −523 m³/s). The September 95 % interval (24,906–42,159) did cover the observed 41,115. No setting was changed after seeing the test values; the freeze is recorded in `results/model_selection_freeze.md` and was committed before the 2026 values were added.
- **Sensitivity checks (notebooks 04–05).** ETS with heuristic initialisation gives a backtest MAE of 3,577 m³/s (estimated initialisation: 3,749), still behind SARIMA (3,253). On training data the top three SARIMA candidates are within 2 AICc points: (1,0,0)(0,1,2) 6,064.8, (1,0,0)(1,1,1) 6,065.1 and (1,0,1)(1,1,1) 6,066.5; the selected order also matches the ACF/PACF and was frozen before 2026. ETS variants considered were ETS(A,N,A) 5,402.9, ETS(A,Ad,M) 5,386.0, ETS(A,N,M) 5,399.0 and ETS(A,Ad,A) 5,430.6 AICc; ETS(A,N,A) was kept as the proposed additive model. The ranking does not depend on these choices.

## Final forecast and decision support

The final forecast covers **January–December 2027**, from the frozen SARIMA(1,0,0)(0,1,2)₁₂ refitted on all 359 complete months (1997-01 to 2026-11, origin 2026-11). December 2026 is incomplete on the forecast date, so the 2027 months are forecast steps 2–13 from the origin. Values and 95 % intervals are in `results/forecasts.csv`; the figure is `results/figures/fig_10_final_forecast_2027.png`.

- **Peak:** September 2027 at 35,353 m³/s (95 % interval 24,520–46,186), against a 1997–2025 September mean of 32,892 m³/s; August 2027 is 31,661 m³/s (20,828–42,494).
- **Trough:** March 2027 at 740 m³/s (95 % interval 0–11,559), against a March mean of 1,112 m³/s.
- **Reading it as a planner:** the model predicts a near-normal year close to the long-run seasonal cycle. The decision-relevant input is the width of the band: the September interval spans about 21,700 m³/s and covers both a moderate and a strong flood season, and the upper bound (about 46,000 m³/s) is the prudent planning ceiling for flood preparedness. The band is truncated at zero because negative discharge is impossible, and it should be read as a minimum width because residuals are fat-tailed.
- **Before the submission deadline (2 January 2027, 23:59 on Teams):** when December 2026 is complete, run `python src/fetch_glofas_openmeteo.py`, update the hardcoded 2026-11 origin and date assertions in `notebooks/project/06_final_forecast.ipynb`, and re-run it; the origin moves to 2026-12 and the 2027 numbers refresh slightly. No model setting changes.

## Repository layout

```
README.md | requirements.txt | .gitignore
data/README.md, raw/, processed/            (raw JSON, monthly CSV and all intermediate outputs committed)
notebooks/project/
  01_data_exploration.ipynb      A3.1: audit, plot, STL, stationarity, ACF/PACF
  02_data_preparation.ipynb      A3.2: audit, split, preparation rules
  03_baseline_forecasting.ipynb  A3.2: protocol, seasonal naive, random walk
  04_model_implementation.ipynb  A3.2: ETS and SARIMA, validation comparison
  05_model_evaluation.ipynb      A3.3: backtest, residuals, freeze, 2026 test
  06_final_forecast.ipynb        A4.1: final fit, 2027 forecast, verification
results/
  README.md
  model_comparison.csv           one row per model: validation, backtest and test metrics
  forecasts.csv                  2027-01 to 2027-12 forecasts with 95% bounds
  model_selection_freeze.md      frozen selection and evaluation protocol
  figures/                       labelled plots (see Figures), including the selected-cell map
docs/
  project_proposal.md, team_contributions.md, presentation_outline.md, defence_prep.md,
  assessment_rubrics.md, checkpoint_checklist.md, getting_started.md,
  scaffold_workflow.md, resources.md, report.pdf
  logos/tech/    technology logos used in the README, report appendix and slide 26
presentation/  slides (.pptx), speaker script (.md) and logos
declarations/  four signed AI use and academic responsibility declarations (one PDF per member)
src/           fetch_glofas_openmeteo.py (Open-Meteo Flood API read of the GloFAS v4 cell)
app/           standalone Streamlit web app (see Streamlit web app)
  app.py         entry point: st.navigation over the six pages
  config.py      project info, team, file paths
  data_loader.py cached data access + live SARIMA(1,0,0)(0,1,2)12 refit
  requirements.txt, .streamlit/config.toml
  views/         home.py, data_explorer.py, eda.py, forecast.py,
                 model_performance.py, about.py
```

## Technology stack

**Python 3.14** · **pandas** · **NumPy** · **SciPy** · **statsmodels** · **matplotlib** · **Jupyter** · **Streamlit** · **GitHub**  
**Data:** GloFAS v4 reanalysis via the Open-Meteo Flood API

Python and Jupyter for the six analysis notebooks; pandas and NumPy for data work; statsmodels for SARIMA and ETS; SciPy for statistical tests; matplotlib for the figures; Streamlit for the web viewer in `app/`; GitHub for version control and the public repository. The tool logos appear at the top of this README and belong to their respective projects.

## Repository setup and reproduction

1. Clone this repository. From the repository root install the packages: `python -m pip install -r requirements.txt`.
2. Refresh or rebuild the data (the committed raw JSON and monthly CSV are overwritten with a fresh fetch):

```bash
# Open-Meteo Flood API, no account needed; requests data up to today
# writes data/raw/kratie_glofas_daily_openmeteo.json and data/processed/kratie_glofas_monthly.csv
python src/fetch_glofas_openmeteo.py
```

3. Run `jupyter notebook` and run `notebooks/project/01` to `06` in order from the repository root. Each notebook finds the root itself, prints the source file and asserts its alignment checks. Notebook 05 takes about 3 minutes because of the 108-origin backtest. Notebook 02 writes `data/processed/model_train.csv` and `model_validation.csv` for 03–04; notebook 05 writes `results/model_comparison.csv`; notebook 06 writes `results/forecasts.csv` and confirms the required outputs exist.
4. Recorded environment: Python 3.14, pandas 3.1.2, NumPy, statsmodels 0.15.0, scipy, matplotlib, Jupyter/nbconvert 7.18.0; packages listed in `requirements.txt`. Data retrieval and file names are documented in [data/README.md](data/README.md).

## Streamlit web app

An interactive web app lives in `app/`. It is a **standalone** Streamlit app: it reads the committed data, results and figures directly — no API server, database or model file to manage — and refits the frozen SARIMA specification live for the interactive forecast.

**Live app:** [https://mekongflow-g05.streamlit.app](https://mekongflow-g05.streamlit.app)

```
data/raw + data/processed  ──▶  statsmodels SARIMA(1,0,0)(0,1,2)12 refit  (interactive forecast)
results/*.csv, results/figures/*.png  ──▶  Streamlit pages (app/views/)
```

**Run** (from the repository root):

```bash
python -m pip install -r app/requirements.txt   # streamlit, pandas, numpy, scipy, statsmodels, matplotlib
streamlit run app/app.py
```

Open http://localhost:8501. On the first visit the app reads `data/processed/kratie_glofas_monthly.csv`, the raw daily JSON, `results/model_comparison.csv`, `results/forecasts.csv`, `results/model_selection_freeze.md` and the figures in `results/figures/`.

| Page | What it shows |
|---|---|
| **Home** | Project overview, headline cards (359 complete months, SARIMA, held-out 2026 test MAE 3,715 m³/s, 2027 peak 35,353 m³/s) and the 2027 forecast chart with a plain-language planner reading |
| **Data Explorer** | Monthly discharge chart with period selector, chronological train/validation/test split table, summary statistics, annual means and extremes, seasonal cycle, raw daily API metadata, data table and CSV download |
| **EDA** | Training-period (1997–2023) figures from notebook 01 — series, annual means/extremes, seasonality, STL, ACF/PACF — and the selected GloFAS cell map |
| **Forecast** | The frozen January–December 2027 forecast (table, chart, peak/trough cards, CSV download), plus an **interactive SARIMA refit**: choose any complete month as origin and a horizon of 1–36 months |
| **Model** | Validation (2024–25), 108-origin backtest and held-out 2026 test results for SARIMA, ETS, seasonal naïve and random walk; MAE/RMSE bar charts, backtest error by horizon, diagnostic figures, residual checks and the full frozen protocol |
| **About** | Team and roles, data provenance, methodology, headline results, limitations and reproducibility |

**Interactive forecast.** The refit uses the frozen specification — SARIMA(1,0,0)(0,1,2)₁₂, `trend='n'`, no preprocessing — fitted only on complete months up to the chosen origin, so no future data leaks in. It returns Gaussian 95% intervals truncated at zero. With origin **2026-11** and horizon **13**, the January–December 2027 rows (steps 2–13) reproduce `results/forecasts.csv` exactly (≤ 0.0001 m³/s difference from statsmodels version rounding).

**Notes**

- The app only reads committed files; it never edits `data/`, `results/` or figures.
- Numbers reflect the data vintage committed to the repository (2026-12-21: 359 complete months to 2026-11). After refreshing the data or re-running notebooks, reload the app and it picks up the new files; the origin defaults to the latest complete month.
- Deploying: on Streamlit Community Cloud, point the app at `app/app.py` in this repository. No secrets or backend URL are needed.

## Progress

| Checkpoint | Due | Status | Artifact |
|---|---|---|---|
| Topic registration | 17 Dec 2026 | Approved | Registration sheet row G05; [docs/project_proposal.md](docs/project_proposal.md) |
| A3.1 Problem and data suitability | 21 Dec 2026 | Submitted state (tag `a3.1`) | `notebooks/project/01_data_exploration.ipynb`, proposal, data README, contribution log |
| A3.2 Baseline and models | 25 Dec 2026 | Complete (tag `a3.2`) | `notebooks/project/02`–`04`, `results/figures/fig_05_baseline_validation.png`, `fig_06_holdout_forecast.png` |
| A3.3 Validation and evaluation | 30 Dec 2026 | Complete (tag `a3.3`) | `notebooks/project/05_model_evaluation.ipynb`, `results/model_comparison.csv`, `results/model_selection_freeze.md` |
| A4.1 Final portfolio | 2 Jan 2027, 23:59 (Teams; guide lists 4 Jan) | Complete (tag `a4.1`) | `notebooks/project/06_final_forecast.ipynb`, `results/forecasts.csv`, `presentation/TSA301-M1-G5-MekongFlow_Slides.pptx`, `docs/report.pdf` |
| A4.2 Individual defence | 4 Jan 2027 | Preparation | each member must be ready; contribution evidence in `docs/team_contributions.md` |

Open team items (must be closed before submission): each teammate records their real contribution and review evidence in `docs/team_contributions.md`; lecturer access via the public link (or invite the lecturer's GitHub account if the class requires it).

## Report

| File | What it is |
|---|---|
| `docs/report.pdf` | Standalone 14-page final project report: executive summary, data and quality, EDA, methodology, validation and 2026 test, 2027 forecast, limitations and references, with eight key figures, plus appendix pages on the Streamlit web app and tool stack, and on sensitivity checks |

## Presentation

| File | What it is |
|---|---|
| `presentation/TSA301-M1-G5-MekongFlow_Slides.pptx` | Final presentation slides, 17 main slides + 9 appendix slides, 16:9, speaker notes on every slide (updated 2026-12-21 with the selected-cell map, refreshed data, re-run results and all figures; appendix slide 26 added 2026-12-30 for the Streamlit web app and tool stack). This PPTX is the slide file for submission. |
| `presentation/Speaker_Script.md` | Full script, timing, Q&A preparation, numbers cheat sheet, appendix lines |
| `presentation/logos/` | RUPP, Faculty of Engineering and DSE logos used on the title slide |
| `docs/logos/tech/` | Technology logos (Python, pandas, NumPy, SciPy, statsmodels, matplotlib, Jupyter, Streamlit, GitHub) used in the README, report appendix and slide 26 |

Run of show: 12 minutes, four speakers, three minutes each (Theara 1–7, Udomvirak 8–10, Youpheng 11–13, Sela 14–17).

Defence preparation: [docs/defence_prep.md](docs/defence_prep.md) — the five core “Defend Your Decisions” answers plus likely follow-up questions.

## Figures

**Study area (selected GloFAS cell)**

![Selected GloFAS grid cell at Kratie](results/figures/fig_00_kratie_cell_map.png)

**Exploration (training period 1997–2023, notebook 01)**

![Monthly discharge at Kratie, training period](results/figures/fig_01_series_train.png)

![Annual means and extremes, training period](results/figures/fig_02_annual_train.png)

![Seasonal cycle and monthly spread, training period](results/figures/fig_03_seasonality_train.png)

![STL decomposition, training period](results/figures/fig_04_stl_train.png)

![ACF and PACF, level and seasonal difference, training period](results/figures/fig_05_acf_pacf_train.png)

**Baseline and models (notebooks 03–04, validation 2024–2025)**

![Baseline validation forecasts](results/figures/fig_05_baseline_validation.png)

![24-month validation forecasts](results/figures/fig_06_holdout_forecast.png)

**Evaluation (notebook 05)**

![Rolling-origin backtest](results/figures/fig_07_backtest.png)

![Residual diagnostics](results/figures/fig_08_residual_diagnostics.png)

![Held-out 2026 test](results/figures/fig_11_test_2026.png)

**Final forecast (notebook 06)**

![2027 forecast](results/figures/fig_10_final_forecast_2027.png)

## References and AI use

**Data.** River discharge comes from the GloFAS v4 reanalysis (Copernicus Emergency Management Service; DOI 10.24381/cds.a4fdd6b9), developed by the Copernicus Emergency Management Service and the Joint Research Centre, accessed through the Open-Meteo Flood API, which serves the same GloFAS field. The MRC Data Portal is the intended source for observed Kratie discharge if access is granted.

**Software.** Python, with pandas, NumPy, statsmodels, scipy, matplotlib, Jupyter and Streamlit (web app); package names are listed in `requirements.txt`, and the recorded versions are in the reproduction step above.

**AI assistance.** Generative AI tools were used to help write and debug the analysis code, and to draft and format this README, the explanatory text in the notebooks, and the presentation. Every number reported in this repository was recomputed from the data and checked by the group, which remains responsible for the analysis and its interpretation.
