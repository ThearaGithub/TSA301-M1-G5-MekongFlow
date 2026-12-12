# TSA301-M1-G5-MekongFlow

Final project for TSA301 Time Series Analysis, Module 1

**Group G05**

| Name | Role |
|---|---|
| Khann Udomvirak | Team leader |
| Khon Sotheara | Member |
| Cheang Youpheng | Member |
| Chea Sela | Member |

## Topic

**Forecasting monthly Mekong River discharge at Kratie, Cambodia, using SARIMA and exponential smoothing**

- **Category:** Water resources
- **Target variable:** monthly mean river discharge (m3/s)
- **Frequency:** monthly
- **Forecast horizon:** 12 months (one full monsoon cycle)

## Objective

Forecast monthly Mekong discharge at Kratie 12 months ahead and compare
SARIMA and exponential smoothing (ETS) against a seasonal-naive baseline, so
the value of the models over a naive reference is explicit and testable.

## Intended decision

Flood-season preparedness, reservoir and dam release scheduling, and
irrigation/fisheries planning along the Mekong and the Tonle Sap flood pulse.

## Data

| Source | Content | Access |
|---|---|---|
| GloFAS (Copernicus EMS), [dataset page](https://ewds.climate.copernicus.eu/datasets/cems-glofas-historical) | Daily gridded river discharge, 0.05 deg, 1979 to near real time | Free, registration + CDS API |
| Open-Meteo Flood API (interim preview) | Daily GloFAS v4 discharge at 12.525 N, 105.925 E, 1997–2025 | Free, no account |
| MRC Data Portal, [portal](https://portal.mrcmekong.org) | Observed daily discharge, Kratie station 014901, 1924 to present | Paid request (USD 2.50), used as validation if obtained |

**Which cell is actually used.** The registered official extraction targets the
main-channel cell at **12.475–12.525 N, 106.025–106.050 E** (Copernicus
`cems-glofas-historical`, 1979–present). The interim series used for the current
notebooks is an Open-Meteo read of the same GloFAS v4 field at a **neighbouring
main-channel cell, 12.525 N, 105.925 E**, covering **1997–2025**. The API returns
nulls before 1997, so the preview starts in 1997. When
`data/processed/glofas_kratie_monthly.csv` exists, it supersedes the preview and
the notebooks re-run unchanged.

Daily discharge is aggregated to monthly means to match the forecast frequency.
The aggregation was checked against the raw daily series: 348 complete months,
no gaps or duplicates, and the monthly means match the daily calculation to
better than 1e-9 m³/s. Low-flow magnitudes in the preview are lower than gauged
Kratie dry-season flows (302 m³/s in 2024 versus a normal dry-season flow above
1,000 m³/s), so absolute dry-season values are treated as modelled, not gauged;
the seasonal shape and year-to-year ordering are what the project uses.

Alternative topic (registered with the lecturer, not the main analysis):
forecasting monthly Tonle Sap Lake water level from satellite altimetry
([DAHITI, lake 103](https://dahiti.dgfi.tum.de/en/103/)).

## Method

1. Exploratory analysis: time plot, monthly boxplots, STL decomposition.
2. Stationarity: ACF/PACF, ADF and KPSS, seasonal differencing if required.
3. Models: SARIMA (orders justified from ACF/PACF, not trial and error) and ETS.
4. Benchmarks: seasonal naive and random walk.
5. Evaluation: rolling-origin backtest with MAE, RMSE and MASE; residual
   diagnostics (Ljung-Box, normality) and forecast intervals.

## Structure

```
data/raw/        downloaded source data (not committed)
data/processed/  cleaned monthly series
notebooks/       analysis notebooks
src/             reusable scripts
figures/         exported plots used in the report
presentation/    final slides, speaker script, PDF copies
```

## Progress

| Checkpoint | Status | Artifact |
|---|---|---|
| CP1: problem and data suitability | Complete | `notebooks/01_eda_kratie.ipynb` |
| CP2: baselines and models | Complete | `notebooks/02_models_kratie.ipynb` |
| Final presentation | Ready | `presentation/` |

CP2 fits SARIMA(1,0,0)(0,1,2)₁₂ and ETS(A,N,A), benchmarks both
against seasonal naive and a random walk, and evaluates them on a
24-month holdout and a 108-origin rolling backtest. SARIMA has the
lowest backtest MAE (3,248 m³/s vs 3,811 for seasonal naive); the
residual Ljung-Box test does not reject white noise at lags 12, 24
or 36. The 2026 forecast and its limitations are in the notebook.

## Presentation

| File | What it is |
|---|---|
| `presentation/TSA301-M1-G5-MekongFlow_Slides.pptx` | 16 slides + 3 appendix slides, 16:9, speaker notes on every slide |
| `presentation/TSA301-M1-G5-MekongFlow_Slides.pdf` | PDF backup of the deck |
| `presentation/Speaker_Script.md` | Full script, timing, Q&A preparation and numbers cheat sheet |
| `presentation/Speaker_Script.docx` | Printable version of the script |
| `presentation/logos/` | RUPP, Faculty of Engineering and DSE logos used on the title slide |

Run of show: 12 minutes, four speakers, three minutes each.

| Speaker | Slides | Section |
|---|---|---|
| Theara | 1–6 | Problem, data, what the series says |
| Udomvirak | 7–9 | Stationarity, SARIMA, ETS, evaluation design |
| Youpheng | 10–12 | Holdout, 108-origin backtest, residuals |
| Sela | 13–16 | 2026 forecast, decisions, limitations |

## Figures

**Monthly discharge at Kratie, 1997–2025**

![Monthly discharge at Kratie](figures/fig_01_series.png)

**Seasonal cycle and monthly spread**

![Seasonal cycle and monthly spread](figures/fig_03_seasonality.png)

**CP2 evaluation**

![24-month holdout forecast](figures/fig_06_holdout_forecast.png)

![Rolling-origin backtest](figures/fig_07_backtest.png)

![Residual diagnostics](figures/fig_08_residual_diagnostics.png)

**2026 forecast**

![2026 forecast](figures/fig_09_forecast_2026.png)

## Acknowledgements

**Data.** River discharge comes from the Copernicus Emergency Management
Service GloFAS v4 reanalysis (`cems-glofas-historical`, DOI
10.24381/cds.a4fdd6b9), developed by the Copernicus Emergency Management
Service and the Joint Research Centre. The interim series used by the
notebooks was accessed through the Open-Meteo Flood API, which serves the same
GloFAS field. The MRC Data Portal is the intended source for observed Kratie
discharge if access is granted.

**Software.** Python, with pandas, NumPy, statsmodels, matplotlib and Jupyter;
versions are pinned in `requirements.txt`.

**AI assistance.** Generative AI tools were used to help write and debug the
analysis code, and to draft and format this README, the explanatory text in the
notebooks, and the presentation. Every number reported in this repository was
recomputed from the data and checked by the group, which remains responsible
for the analysis and its interpretation.
