import matplotlib.pyplot as plt
import pandas as pd
import streamlit as st

import config
import data_loader

st.title("🔮 Forecast")

forecasts = data_loader.load_forecasts()
complete = data_loader.load_complete_series()
months = data_loader.complete_months()
last_complete = months.max()

# ===========================================================================
# 1. Frozen 2027 forecast (committed results)
# ===========================================================================
st.subheader("Frozen forecast: January–December 2027")
st.caption(
    f"Source: `results/forecasts.csv` · {forecasts['model'].iloc[0]} refitted on all "
    f"{len(complete)} complete months ({complete.index.min():%Y-%m} to {last_complete:%Y-%m}), "
    f"origin {forecasts['origin'].iloc[0]} · 2027 months are horizon steps 2–13."
)

peak = forecasts.loc[forecasts["forecast_m3s"].idxmax()]
trough = forecasts.loc[forecasts["forecast_m3s"].idxmin()]
c1, c2, c3, c4 = st.columns(4)
c1.metric("Peak", f"{peak['forecast_m3s']:,.0f} m³/s", help=f"{peak['month']:%B %Y}")
c2.metric("Peak 95% interval", f"{peak['lower_95_m3s']:,.0f}–{peak['upper_95_m3s']:,.0f} m³/s",
          help="Plausible range for the flood-season peak")
c3.metric("Trough", f"{trough['forecast_m3s']:,.0f} m³/s", help=f"{trough['month']:%B %Y}")
c4.metric("Planning ceiling", f"{forecasts['upper_95_m3s'].max():,.0f} m³/s",
          help="Highest upper 95% bound in 2027 (September)")

# Long-run monthly climatology 1997-2025 as a reference (training-era mean).
clim = complete.loc[:"2025-12-01"].groupby(complete.loc[:"2025-12-01"].index.month).mean()

table = forecasts[["month", "forecast_m3s", "lower_95_m3s", "upper_95_m3s", "horizon_step"]].copy()
table.insert(1, "month_label", table["month"].dt.strftime("%b %Y"))
table["climatology_1997_2025"] = table["month"].dt.month.map(clim).round(0)
table = table.rename(
    columns={
        "month_label": "Month",
        "forecast_m3s": "Forecast (m³/s)",
        "lower_95_m3s": "Lower 95% (m³/s)",
        "upper_95_m3s": "Upper 95% (m³/s)",
        "horizon_step": "Horizon step",
        "climatology_1997_2025": "1997–2025 mean (m³/s)",
    }
)
for col in ["Forecast (m³/s)", "Lower 95% (m³/s)", "Upper 95% (m³/s)", "1997–2025 mean (m³/s)"]:
    table[col] = table[col].round(0).map(lambda v: f"{v:,.0f}")
st.dataframe(table, width="stretch", hide_index=True)

col_fig, col_note = st.columns([1.5, 1])
with col_fig:
    fig_path = data_loader.figure_path("fig_10_final_forecast_2027.png")
    if fig_path.exists():
        st.image(str(fig_path), width="stretch",
                 caption="Final forecast, 2027 (origin 2026-11). Shaded band: 95% interval, lower bound at 0.")
    else:
        st.warning("Figure fig_10_final_forecast_2027.png not found.")
with col_note:
    st.markdown("**How to read it as a planner**")
    st.markdown(
        f"""
- The central path is close to a normal year (September forecast
  {peak['forecast_m3s']:,.0f} m³/s vs a 1997–2025 September mean of
  {clim.loc[9]:,.0f} m³/s).
- The **width of the band** is the decision-relevant input: the September
  95% interval spans about
  {peak['upper_95_m3s'] - peak['lower_95_m3s']:,.0f} m³/s and covers both a
  moderate and a strong flood season.
- The upper bound (~{peak['upper_95_m3s']:,.0f} m³/s in September) is a
  prudent planning ceiling for flood preparedness.
- The band is truncated at zero (discharge cannot be negative) and is a
  **minimum** uncertainty width because residuals are fat-tailed.
- December 2026 is incomplete (21 of 31 days) on the forecast date, so 2027
  months are forecast steps 2–13 from origin 2026-11.
"""
    )

st.download_button(
    "Download 2027 forecast CSV",
    forecasts.to_csv(index=False).encode("utf-8"),
    file_name="forecasts.csv",
    mime="text/csv",
)

st.divider()

# ===========================================================================
# 2. Interactive refit
# ===========================================================================
st.subheader("Interactive SARIMA refit")
st.write(
    "Choose an origin (the last complete month the model may see) and a horizon. "
    "The app refits the frozen specification — SARIMA(1,0,0)(0,1,2)₁₂, `trend='n'`, no "
    "preprocessing — on complete months up to that origin only, then forecasts the next "
    "months with Gaussian 95% intervals truncated at zero. Refitting takes a few seconds."
)
st.caption(
    f"To reproduce the official 2027 forecast, keep the origin at {last_complete:%Y-%m} "
    "and set the horizon to at least 13 (steps 2–13 are January–December 2027)."
)

origin_options = list(months[::-1])
origin = st.selectbox(
    "Forecast origin (last month used for fitting)",
    origin_options,
    index=0,
    format_func=data_loader.fmt_month,
)
horizon = st.slider("Forecast horizon (months)", min_value=1, max_value=36, value=13, step=1)

try:
    with st.spinner("Fitting SARIMA on complete months up to the origin…"):
        fc = data_loader.run_sarima_forecast(origin.strftime("%Y-%m-%d"), int(horizon))
except Exception as exc:  # pragma: no cover - shown to the user
    st.error(f"Could not fit the model: {exc}")
    st.stop()

fit_end = pd.Timestamp(origin)
n_fit = int((complete.index <= fit_end).sum())
st.success(
    f"Fitted on {n_fit} complete months ({complete.index.min():%Y-%m} to {fit_end:%Y-%m}); "
    f"forecasting {horizon} month(s): {fc['month'].min():%Y-%m} to {fc['month'].max():%Y-%m}."
)

# --- Chart: recent history + forecast band ---------------------------------
hist = complete.loc[:fit_end].tail(60)
fig, ax = plt.subplots(figsize=(11, 4.4))
ax.plot(hist.index, hist.values, color="black", lw=1.2, label="Observed monthly discharge (complete months)")
ax.fill_between(fc["month"], fc["lower_95_m3s"], fc["upper_95_m3s"],
                color="#1f4e79", alpha=0.15, label="95% forecast interval (lower bound at 0)")
ax.plot(fc["month"], fc["forecast_m3s"], color="#1f4e79", lw=2, marker="o", ms=3,
        label=f"SARIMA forecast from origin {fit_end:%Y-%m}")
ax.axvline(fit_end, color="#7f7f7f", ls=":", lw=1)
ax.set_title(f"SARIMA(1,0,0)(0,1,2)₁₂ forecast — origin {fit_end:%Y-%m}, horizon {horizon} months")
ax.set_xlabel("Month")
ax.set_ylabel("Discharge (m³/s)")
ax.grid(alpha=0.3)
ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)
ax.legend(frameon=False, fontsize=9, loc="upper left")
fig.tight_layout()
st.pyplot(fig)
plt.close(fig)

# --- Forecast table ---------------------------------------------------------
out = fc[["month", "horizon_step", "forecast_m3s", "lower_95_m3s", "upper_95_m3s"]].copy()
out["month"] = out["month"].dt.strftime("%b %Y")
for col in ["forecast_m3s", "lower_95_m3s", "upper_95_m3s"]:
    out[col] = out[col].round(0).map(lambda v: f"{v:,.0f}")
out = out.rename(
    columns={
        "month": "Month",
        "horizon_step": "Horizon step",
        "forecast_m3s": "Forecast (m³/s)",
        "lower_95_m3s": "Lower 95% (m³/s)",
        "upper_95_m3s": "Upper 95% (m³/s)",
    }
)
st.dataframe(out, width="stretch", hide_index=True)
st.download_button(
    "Download this forecast CSV",
    fc.to_csv(index=False).encode("utf-8"),
    file_name=f"sarima_forecast_origin_{fit_end:%Y-%m}.csv",
    mime="text/csv",
)

if not (fit_end == last_complete):
    st.warning(
        "This is an exploratory refit from an earlier origin using only the data available up to "
        "that month (a backtest-style forecast). It is not the official frozen 2027 forecast."
    )
