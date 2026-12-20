# TSA301-M1-G5-MekongFlow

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
| Khann Udomvirak | Khannudomvirak | Team leader; registration, proposal and model-selection review; presentation: stationarity and models |
| Khon Sotheara | ThearaGithub | Data retrieval and checks, EDA, modelling notebooks, README |
| Cheang Youpheng | Youpheng70 | Evaluation protocol, backtest and residual review; presentation: holdout and backtest |
| Chea Sela | Zayn-Trippo | Forecast interpretation, decision use and limitations; presentation: forecast and decisions |

Contribution log: [docs/team_contributions.md](docs/team_contributions.md).

## Data and forecasting task

- **Source, licence and access date:** Copernicus Emergency Management Service GloFAS v4.0 reanalysis (`cems-glofas-historical`, https://ewds.climate.copernicus.eu/datasets/cems-glofas-historical, DOI 10.24381/cds.a4fdd6b9), free Copernicus licence with registration. Interim series accessed 2026-12-11 through the Open-Meteo Flood API, which serves the same GloFAS field. Observed validation source (pending access): MRC Data Portal, Kratie station 014901, https://portal.mrcmekong.org (paid request, USD 2.50).
- **Geographical coordinates:** the registered official extraction targets the main-channel cell at **12.475–12.525°N, 106.025–106.050°E** (1979–present). The interim series uses the neighbouring main-channel cell at **12.525°N, 105.925°E**, about 7 km west of Kratie town; the cell nearest the town centre (12.48°N, 106.02°E) is a small tributary carrying about 4 m³/s and is not used.
- **Time index, units and frequency:** month-start index (`YYYY-MM-01`), discharge in m³/s, monthly means of daily values.
- **Target variable:** monthly mean river discharge (m³/s).
- **Forecast horizon (number of periods):** 12 months, one full monsoon cycle.
- **Data quality and limitations:** 348 complete monthly values, 1997-01 to 2025-12 (29 seasonal cycles), no gaps or duplicate months; each monthly value equals the mean of its daily values (maximum absolute difference 1.46e-11 m³/s). Low-flow magnitudes are lower than gauged Kratie dry-season flows (302 m³/s in 2024 against a normal dry-season flow above 1,000 m³/s), so absolute dry-season values are treated as modelled, not gauged. Full record: [data/README.md](data/README.md).

### Provenance of the series used

The registered official extraction targets the main-channel cell at 12.475–12.525°N, 106.025–106.050°E from Copernicus `cems-glofas-historical` (1979–present). The interim series used for the current notebooks is an Open-Meteo read of the same GloFAS v4 field at the neighbouring main-channel cell 12.525°N, 105.925°E, covering 1997-01 to 2025-12. The API returns nulls before 1997, so the preview starts in 1997. When `data/processed/glofas_kratie_monthly.csv` exists, it supersedes the preview and the notebooks re-run unchanged. Both notebooks print the file they read, so it is always clear whether the official or the interim series was used.

Alternative topic (registered with the lecturer, not the main analysis): forecasting monthly Tonle Sap Lake water level from satellite altimetry ([DAHITI, lake 103](https://dahiti.dgfi.tum.de/en/103/)).

## Methodology

1. **Exploratory analysis (notebook 01, training period only):** time plot, annual means and extremes, monthly climatology and distribution, STL decomposition, ADF/KPSS stationarity tests, ACF/PACF. Findings: seasonality dominates (seasonal strength 0.880, trend 0.055); no persistent trend; seasonal differencing needed.
2. **Validation design and leakage safeguards:** chronological split — training 1997-01 to 2023-12 (324 months), validation 2024-01 to 2025-12 (24 months), final test 2026-01 to 2026-12 (12 months, held out). Orders and preprocessing use training data only; model selection uses validation only; the test actuals are used once after the selection is frozen.
3. **Baseline:** seasonal naïve (lag 12), with a random walk as a secondary reference.
4. **Candidate models:** simple exponential smoothing (taught starting method), ETS, and SARIMA(p,d,q)(P,1,Q)₁₂ with orders justified from ACF/PACF (D = 1, no forced trend).
5. **Evaluation:** 24-month validation comparison, rolling-origin backtest (108 origins, 12-month horizon) with MAE, RMSE and MASE, residual diagnostics (Ljung-Box, Jarque-Bera), and held-out 2026 test evaluation once the selection is frozen.

The scaffold notebooks are being completed in order — see [Repository layout](#repository-layout).

## Results

Preliminary validation results (2024–2025 holdout and 108-origin rolling backtest) are in the working model notebook `notebooks/02_models_kratie.ipynb`. SARIMA(1,0,0)(0,1,2)₁₂ has the lowest validation and backtest MAE/RMSE; the residual Ljung-Box test does not reject white noise at lags 12, 24 or 36. The validation comparison table and held-out 2026 test results will be recorded in `results/model_comparison.csv` and `notebooks/project/05_model_evaluation.ipynb` for A3.3.

## Final forecast and decision support

The current 12-month forecast covers January–December 2026, refit on all observations to 2025-12. It predicts a near-climatological year with a September peak near the historical September mean and a March trough near the historical March mean. The decision-relevant feature is the width of the 95 % interval (for September, roughly 24,900–42,100 m³/s), which covers both a moderate and a strong flood season. Intervals are truncated at zero (negative discharge is impossible) and should be read as a minimum uncertainty band because residuals are fat-tailed. After the frozen 2026 test evaluation, the final portfolio forecast will target 2027 using observations through 2026.

## Repository layout

```
README.md | requirements.txt | .gitignore
data/README.md, raw/, processed/
notebooks/project/
  01_data_exploration.ipynb      A3.1 (complete)
  02_data_preparation.ipynb      A3.2
  03_baseline_forecasting.ipynb  A3.2
  04_model_implementation.ipynb  A3.2
  05_model_evaluation.ipynb      A3.3
  06_final_forecast.ipynb        A4.1 / A4.2
notebooks/02_models_kratie.ipynb working draft of the models (being folded into 02–06)
results/
  README.md, figures/, model_comparison.csv, forecasts.csv
docs/
  project_proposal.md, team_contributions.md, presentation_outline.md,
  assessment_rubrics.md, checkpoint_checklist.md, getting_started.md,
  scaffold_workflow.md, resources.md
presentation/  slides and speaker script (final slides to be saved as docs/presentation.pdf)
src/           data retrieval scripts
```

## Repository setup and reproduction

1. Clone this repository. From the repository root install the packages: `python -m pip install -r requirements.txt`.
2. Rebuild the data (not committed because `data/` is ignored):

```bash
# interim series, no account needed (writes data/processed/kratie_glofas_monthly.csv)
python src/preview_glofas_openmeteo.py

# or the official Copernicus extraction, needs ~/.cdsapirc
# (writes data/processed/glofas_kratie_monthly.csv, which takes priority)
python src/fetch_glofas.py
```

3. Run `jupyter notebook` and complete/run the notebooks in `notebooks/project/` in order (`01` to `06`). Working draft: `notebooks/02_models_kratie.ipynb`.
4. Recorded environment: Python 3.14, pandas 3.1.2, NumPy, statsmodels 0.15.0, scipy, matplotlib, Jupyter/nbconvert 7.18.0; packages listed in `requirements.txt`. Data retrieval and file names are documented in [data/README.md](data/README.md).

## Progress

| Checkpoint | Due | Status | Artifact |
|---|---|---|---|
| Topic registration | 17 Dec 2026 | Approved | Registration sheet row G05; [docs/project_proposal.md](docs/project_proposal.md) |
| A3.1 Problem and data suitability | 21 Dec 2026 | Ready for team review | `notebooks/project/01_data_exploration.ipynb`, proposal, data README, contribution log |
| A3.2 Baseline and models | 25 Dec 2026 | In progress | draft in `notebooks/02_models_kratie.ipynb`; to be split into notebooks 02–04 |
| A3.3 Validation and evaluation | 30 Dec 2026 | Planned | notebook 05, `results/model_comparison.csv` |
| A4.1 Final portfolio | 4 Jan 2027 | Planned | notebook 06, `results/forecasts.csv`, `docs/presentation.pdf` |
| A4.2 Individual defence | 4 Jan 2027 | Preparation | every member ready |

## Presentation

| File | What it is |
|---|---|
| `presentation/TSA301-M1-G5-MekongFlow_Slides.pptx` | 16 slides + 3 appendix slides, 16:9, speaker notes on every slide |
| `presentation/Speaker_Script.md` | Full script, timing, Q&A preparation, numbers cheat sheet, appendix lines |
| `presentation/logos/` | RUPP, Faculty of Engineering and DSE logos used on the title slide |

Run of show: 12 minutes, four speakers, three minutes each (Theara 1–6, Udomvirak 7–9, Youpheng 10–12, Sela 13–16). Final slides must also be saved as `docs/presentation.pdf`.

## Figures

**Monthly discharge at Kratie, training period 1997–2023**

![Monthly discharge at Kratie](results/figures/fig_01_series_train.png)

**Seasonal cycle and monthly spread (training)**

![Seasonal cycle and monthly spread](results/figures/fig_03_seasonality_train.png)

**Preliminary model evaluation (draft notebook)**

![24-month holdout forecast](results/figures/fig_06_holdout_forecast.png)

![Rolling-origin backtest](results/figures/fig_07_backtest.png)

![Residual diagnostics](results/figures/fig_08_residual_diagnostics.png)

**2026 forecast**

![2026 forecast](results/figures/fig_09_forecast_2026.png)

## References and AI use

**Data.** River discharge comes from the Copernicus Emergency Management Service GloFAS v4 reanalysis (`cems-glofas-historical`, DOI 10.24381/cds.a4fdd6b9), developed by the Copernicus Emergency Management Service and the Joint Research Centre. The interim series was accessed through the Open-Meteo Flood API, which serves the same GloFAS field. The MRC Data Portal is the intended source for observed Kratie discharge if access is granted.

**Software.** Python, with pandas, NumPy, statsmodels, matplotlib and Jupyter; versions are pinned in `requirements.txt`.

**AI assistance.** Generative AI tools were used to help write and debug the analysis code, and to draft and format this README, the explanatory text in the notebooks, and the presentation. Every number reported in this repository was recomputed from the data and checked by the group, which remains responsible for the analysis and its interpretation.
