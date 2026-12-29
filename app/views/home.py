import pandas as pd
import streamlit as st

import config
import data_loader

st.title(f"{config.PROJECT_ICON} {config.PROJECT_TITLE}")
st.subheader(config.PROJECT_SUBTITLE)
st.write(config.PROJECT_DESCRIPTION)

months = data_loader.complete_months()
comparison = data_loader.load_model_comparison()
forecasts = data_loader.load_forecasts()
daily = data_loader.load_raw_daily()

sarima = comparison.loc[comparison["model"] == "SARIMA"].iloc[0]
peak = forecasts.loc[forecasts["forecast_m3s"].idxmax()]
trough = forecasts.loc[forecasts["forecast_m3s"].idxmin()]

c1, c2, c3, c4 = st.columns(4)
c1.metric("Complete months of data", f"{len(months)}", help=f"{months.min():%Y-%m} to {months.max():%Y-%m}")
c2.metric("Best model", "SARIMA", help="SARIMA(1,0,0)(0,1,2)₁₂, frozen before the 2026 test")
c3.metric("Held-out 2026 test MAE", f"{sarima['test_mae_m3s']:,.0f} m³/s",
          help=f"RMSE {sarima['test_rmse_m3s']:,.0f} m³/s · MASE {sarima['test_mase']:.2f} · 11 complete months")
c4.metric("2027 forecast peak", f"{peak['forecast_m3s']:,.0f} m³/s",
          help=f"{peak['month']:%B %Y} · 95% interval {peak['lower_95_m3s']:,.0f}–{peak['upper_95_m3s']:,.0f} m³/s")

st.divider()

left, right = st.columns([1.6, 1])
with left:
    st.subheader("Final forecast for 2027")
    fig = data_loader.figure_path("fig_10_final_forecast_2027.png")
    if fig.exists():
        st.image(str(fig), width="stretch",
                 caption="SARIMA(1,0,0)(0,1,2)₁₂ refitted on 1997-01 to 2026-11 (359 complete months); "
                         "shaded band is the 95% interval, lower bound truncated at zero.")
    else:
        st.info("Forecast figure not found in results/figures.")

with right:
    st.subheader("2027 at a glance")
    st.markdown(
        f"""
- **Months forecast:** January–December 2027 (origin {forecasts['origin'].iloc[0]})
- **Peak:** **{peak['month']:%B}** at **{peak['forecast_m3s']:,.0f} m³/s**
  (95% interval {peak['lower_95_m3s']:,.0f}–{peak['upper_95_m3s']:,.0f})
- **Trough:** **{trough['month']:%B}** at **{trough['forecast_m3s']:,.0f} m³/s**
  (95% interval {trough['lower_95_m3s']:,.0f}–{trough['upper_95_m3s']:,.0f})
- **Reading it as a planner:** the forecast is near a normal year; the
  decision-relevant number is the width of the band (about
  21,700 m³/s in September). The upper bound (~46,000 m³/s) is a prudent
  planning ceiling for flood preparedness.
"""
    )
    st.info(
        "The 95% band is a **minimum** uncertainty width: residuals are "
        "fat-tailed (Jarque-Bera p ≈ 3e-70), so Gaussian intervals likely understate extremes."
    )

st.divider()

st.subheader("How this app is organised")
col1, col2, col3 = st.columns(3)
with col1:
    st.markdown(
        """
**📊 Data Explorer**  
The monthly GloFAS series, data splits, summary statistics and
interactive charts of discharge over time.
"""
    )
    st.markdown(
        """
**🔍 EDA**  
Figures from the exploratory analysis on the training period
(1997–2023): seasonality, STL decomposition, stationarity, ACF/PACF.
"""
    )
with col2:
    st.markdown(
        """
**🔮 Forecast**  
The frozen 2027 forecast table and chart, plus an interactive
SARIMA refit where you choose the origin and horizon.
"""
    )
    st.markdown(
        """
**📈 Model**  
Validation, 108-origin backtest and held-out 2026 test results for
SARIMA, ETS, seasonal naïve and random walk, with diagnostics.
"""
    )
with col3:
    st.markdown(
        """
**🏠 Home**  
This overview.
"""
    )
    st.markdown(
        """
**ℹ️ About**  
Team, data provenance, methodology, limitations and reproducibility.
"""
    )

st.caption(
    f"Data: GloFAS v4 reanalysis via the Open-Meteo Flood API · "
    f"raw daily record {daily.index.min():%Y-%m-%d} to {daily.index.max():%Y-%m-%d} · "
    f"last complete month {months.max():%Y-%m}."
)
