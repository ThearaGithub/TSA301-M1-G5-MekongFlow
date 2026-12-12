# TSA301-M1-G5-MekongFlow

Final project — TSA301 Time Series Analysis, Module 1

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
| GloFAS (Copernicus EMS) — [dataset page](https://ewds.climate.copernicus.eu/datasets/cems-glofas-historical) | Daily gridded river discharge, 0.05 deg, 1979 to near real time | Free, registration + CDS API |
| MRC Data Portal — [portal](https://portal.mrcmekong.org) | Observed daily discharge, Kratie station 014901, 1924 to present | Paid request (USD 2.50), used as validation if obtained |

GloFAS grid cell nearest Kratie: about 12.48 N, 106.02 E. Daily discharge is
aggregated to monthly means to match the forecast frequency.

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
```

## Progress

| Checkpoint | Status | Artifact |
|---|---|---|
| CP1 — problem and data suitability | Complete | `notebooks/01_eda_kratie.ipynb` |
| CP2 — baselines and models | Complete | `notebooks/02_models_kratie.ipynb` |

CP2 fits SARIMA(1,0,0)(0,1,2)₁₂ and ETS(A,N,A), benchmarks both
against seasonal naive and a random walk, and evaluates them on a
24-month holdout and a 108-origin rolling backtest. SARIMA has the
lowest backtest MAE (3,248 m³/s vs 3,811 for seasonal naive); the
residual Ljung-Box test does not reject white noise at lags 12, 24
or 36. The 2026 forecast and its limitations are in the notebook.

## Acknowledgements

External data sources and any AI assistance used in this project are
acknowledged here as required by the course instructions.
