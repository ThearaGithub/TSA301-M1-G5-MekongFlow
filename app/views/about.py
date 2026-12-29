import streamlit as st

import config

st.title("ℹ️ About")

st.subheader("Project")
st.markdown(
    f"**{config.PROJECT_TITLE}** — {config.PROJECT_SUBTITLE}.  \n"
    f"{config.PROJECT_DESCRIPTION}"
)
st.markdown(
    """
**Intended users:** river and flood planners, reservoir and dam operators, and
irrigation/fisheries planners along the Mekong and Tonle Sap flood pulse.

**Goal:** forecast monthly mean discharge 12 months ahead and compare models against a
seasonal-naïve baseline so the value of each model over a naive reference is explicit and testable.
"""
)

st.subheader("Team")
st.write(f"Class: **{config.CLASS_NAME}** · **{config.GROUP}**")
for member in config.TEAM_MEMBERS:
    st.markdown(f"- {member}")
st.caption("Contribution log: `docs/team_contributions.md`")

st.subheader("Data")
st.write(config.DATA_SOURCE)
st.markdown(
    """
- **Source:** GloFAS v4.0 reanalysis (Copernicus Emergency Management Service, DOI 10.24381/cds.a4fdd6b9),
  accessed through the Open-Meteo Flood API (free, no account, attribution required).
- **Selected cell:** 12.525°N, 105.975°E (0.05° grid, ~5.5 km), covering the Mekong main channel and
  floodplain beside Kratie town. About 22% visible water; mean modelled discharge ≈12,230 m³/s (1997–2026).
- **Target:** monthly mean river discharge (`discharge_m3s`, m³/s), month-start index, monthly frequency.
- **Horizon:** 12 months (one full monsoon cycle).
- **Quality:** no missing values, no duplicate months, no imputation, no transformation; outliers kept.
- **Caveat:** low-flow magnitudes are lower than gauged Kratie dry-season flows, so absolute dry-season
  values are treated as modelled, not gauged. Observed validation (MRC Data Portal, station 014901) is pending access.
"""
)

st.subheader("Methodology")
st.markdown(
    """
1. **Exploratory analysis** (training period 1997-01 to 2023-12 only): time plot, annual means and extremes,
   monthly climatology, STL decomposition, ADF/KPSS stationarity tests, ACF/PACF. Seasonality dominates
   (seasonal strength 0.880, trend strength 0.055); seasonal differencing is needed.
2. **Chronological split:** train 1997-01 to 2023-12 (324 months), validation 2024-01 to 2025-12 (24 months),
   held-out test 2026-01 to 2026-11 (11 complete months; December 2026 incomplete on the vintage).
3. **Protocol:** one fixed multi-step forecast from each origin using only data up to that origin; all models
   scored on identical origins, targets and units.
4. **Candidates:** seasonal naïve (lag 12) baseline, random walk (secondary reference), ETS(A,N,A) and
   SARIMA(p,d,q)(P,1,Q)₁₂ with orders justified from training-only ACF/PACF and AICc.
5. **Selected model:** SARIMA(1,0,0)(0,1,2)₁₂, trend='n', no preprocessing. Selection frozen in
   `results/model_selection_freeze.md` before the 2026 test values were opened; no tuning on test.
6. **Final forecast:** frozen specification refitted on all 359 complete months to 2026-11 and used to
   forecast January–December 2027 with 95% intervals truncated at zero.
"""
)

st.subheader("Headline results")
st.markdown(
    """
| Model | Validation MAE / RMSE (2024–2025) | Backtest MAE / RMSE (108 origins) | Held-out 2026 test MAE / RMSE |
|---|---|---|---|
| **SARIMA(1,0,0)(0,1,2)₁₂** | **2,352 / 3,506** | **3,253 / 5,274** | **3,715 / 5,085** |
| ETS(A,N,A) | 2,756 / 3,904 | 3,749 / 5,541 | 5,024 / 5,452 |
| Seasonal naïve (lag 12) | 2,911 / 4,341 | 3,813 / 6,401 | 4,891 / 6,737 |
| Random walk | 11,237 / 15,986 | 12,946 / 17,303 | 10,589 / 16,415 |

- SARIMA lowers MAE vs seasonal naïve by 19% on validation, 15% over the 108-origin backtest and 24% on the
  held-out 2026 test.
- Residual checks: Ljung-Box does not reject white noise (p = 0.883 / 0.227 / 0.430 at lags 12 / 24 / 36);
  Jarque-Bera rejects normality (p ≈ 3e-70), so Gaussian 95% intervals are a minimum uncertainty band.
- 2027 forecast: peak September 35,353 m³/s (95% interval 24,520–46,186); trough March 740 m³/s
  (95% interval 0–11,559).
"""
)

st.subheader("Limitations")
st.markdown(
    """
- GloFAS is a modelled reanalysis, not a gauge: low-flow magnitudes differ from gauged Kratie flows.
- The 2026 test showed the model under-predicts strong flood peaks and over-predicts falling months.
- Gaussian forecast intervals are too narrow in the tails (residuals are right-skewed and fat-tailed);
  treat the 95% band as a minimum width and the upper bound as a planning ceiling.
- The forecast does not model reservoir operations, rainfall forecasts or climate drivers explicitly.
- Numbers reflect the 2026-12-21 data vintage (December 2026 incomplete). Refreshing the data after
  January 2027 moves the origin to 2026-12 and requires re-running notebooks 05–06.
"""
)

st.subheader("Reproducibility")
st.markdown(
    """
- **Notebooks:** `notebooks/project/01_data_exploration.ipynb` to `06_final_forecast.ipynb` (run in order from the repo root).
- **Data refresh:** `python src/fetch_glofas_openmeteo.py`.
- **Outputs:** `results/model_comparison.csv`, `results/forecasts.csv`, `results/model_selection_freeze.md`, `results/figures/`.
- **Web app:** this Streamlit app lives in `app/` and only reads the committed data, results and figures;
  the interactive forecast refits the frozen SARIMA specification live with statsmodels.
- **Report and slides:** `docs/report.pdf`, `docs/presentation.pdf`,
  `presentation/TSA301-M1-G5-MekongFlow_Slides.pptx`.
"""
)

st.subheader("Architecture")
st.markdown(
    """
**Streamlit (this app)** reads project files directly — no separate API server or database:

```
data/raw + data/processed  →  statsmodels SARIMA refit (interactive page)
results/*.csv, results/figures/*.png  →  Streamlit pages (Home, Data Explorer, EDA, Forecast, Model, About)
```
"""
)
st.caption("TSA301 Time Series Analysis, Module 1 · Group G05 · MekongFlow")
