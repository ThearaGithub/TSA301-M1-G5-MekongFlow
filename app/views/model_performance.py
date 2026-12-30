import pandas as pd
import streamlit as st

import config
import data_loader

st.title("📈 Model performance")

comparison = data_loader.load_model_comparison()
backtest = data_loader.load_backtest_errors()

MODEL_NAMES = {
    "SARIMA": "SARIMA(1,0,0)(0,1,2)₁₂",
    "ETS": "ETS(A,N,A)",
    "Seasonal naive": "Seasonal naïve (lag 12)",
    "Random walk": "Random walk",
}
comparison["Model"] = comparison["model"].map(lambda m: MODEL_NAMES.get(m, m))
sarima = comparison.loc[comparison["model"] == "SARIMA"].iloc[0]
naive = comparison.loc[comparison["model"] == "Seasonal naive"].iloc[0]
ets = comparison.loc[comparison["model"] == "ETS"].iloc[0]

st.subheader("Selected model: SARIMA(1,0,0)(0,1,2)₁₂")
st.caption(
    "Frozen selection: SARIMA(1,0,0)(0,1,2)₁₂, trend='n', MLE fit, no preprocessing. "
    "Selected on 2024–2025 validation and the 108-origin backtest; scored once on held-out 2026. "
    "See `results/model_selection_freeze.md`."
)

c1, c2, c3, c4 = st.columns(4)
c1.metric("Validation MAE (2024–25)", f"{sarima['validation_mae_m3s']:,.0f} m³/s",
          help=f"RMSE {sarima['validation_rmse_m3s']:,.0f} · MASE {sarima['validation_mase']:.2f}")
c2.metric("Backtest MAE (108 origins)", f"{sarima['backtest_mae_m3s']:,.0f} m³/s",
          help=f"RMSE {sarima['backtest_rmse_m3s']:,.0f} · MASE {sarima['backtest_mase']:.2f}")
c3.metric("Held-out 2026 test MAE", f"{sarima['test_mae_m3s']:,.0f} m³/s",
          help=f"RMSE {sarima['test_rmse_m3s']:,.0f} · MASE {sarima['test_mase']:.2f} · "
               f"bias {sarima['test_bias_m3s']:,.0f}")
c4.metric("MAE vs seasonal naïve (test)", f"−{100 * (1 - sarima['test_mae_m3s'] / naive['test_mae_m3s']):.0f}%",
          help="SARIMA lowers test MAE by 24% against the seasonal-naïve baseline")

st.markdown(
    f"""
**Reading the results**

- SARIMA is the most accurate of the four models in **every** evaluation:
  {100 * (1 - sarima['validation_mae_m3s'] / naive['validation_mae_m3s']):.0f}% lower MAE than seasonal naïve on
  validation, {100 * (1 - sarima['backtest_mae_m3s'] / naive['backtest_mae_m3s']):.0f}% in the 108-origin backtest and
  {100 * (1 - sarima['test_mae_m3s'] / naive['test_mae_m3s']):.0f}% on the held-out 2026 test.
- **2026 was harder than validation.** The 2026 flood peak was very strong (August 39,395 and
  September 41,115 m³/s against SARIMA forecasts of 29,632 and 33,532), so the model under-predicted the
  peak and over-predicted the falling months (test bias {sarima['test_bias_m3s']:,.0f} m³/s). The September 95%
  interval (24,906–42,159) did cover the observed 41,115. No setting was changed after seeing test values.
"""
)

# --- Fitted model parameters -------------------------------------------------
st.subheader("Fitted model: SARIMA(1,0,0)(0,1,2)₁₂")
fit = data_loader.fit_final_sarima()
TERM_LABELS = {
    "ar.L1": "AR(1) lag 1",
    "ma.S.L12": "Seasonal MA(1) lag 12",
    "ma.S.L24": "Seasonal MA(2) lag 24",
    "sigma2": "Innovation variance σ²",
}
params = fit["params"].copy()
params["Term"] = params["term"].map(lambda t: TERM_LABELS.get(t, t))
params["Estimate"] = params.apply(
    lambda r: f"{r['estimate']:.4g}" if r["term"] == "sigma2" else f"{r['estimate']:.4f}", axis=1
)
params["Std. error"] = params.apply(
    lambda r: "—" if r["term"] == "sigma2" else f"{r['std_error']:.4f}", axis=1
)
params["p-value"] = params.apply(
    lambda r: "—" if r["term"] == "sigma2" else ("< 0.001" if r["p_value"] < 0.001 else f"{r['p_value']:.3f}"),
    axis=1,
)
st.dataframe(params[["Term", "Estimate", "Std. error", "p-value"]], width="stretch", hide_index=True)
st.caption(
    f"MLE estimates on all {fit['nobs']} complete months (1997-01 to 2026-11), trend='n', "
    f"no preprocessing. AIC {fit['aic']:,.1f} · BIC {fit['bic']:,.1f} · log-likelihood {fit['llf']:,.1f}. "
    "These are the parameters behind the frozen 2027 forecast from origin 2026-11."
)

# --- Comparison table -------------------------------------------------------
st.subheader("All models, all evaluations")
table = pd.DataFrame(
    {
        "Model": comparison["Model"],
        "Val MAE": comparison["validation_mae_m3s"].round(0),
        "Val RMSE": comparison["validation_rmse_m3s"].round(0),
        "Val MASE": comparison["validation_mase"].round(2),
        "Backtest MAE": comparison["backtest_mae_m3s"].round(0),
        "Backtest RMSE": comparison["backtest_rmse_m3s"].round(0),
        "Backtest MASE": comparison["backtest_mase"].round(2),
        "Test 2026 MAE": comparison["test_mae_m3s"].round(0),
        "Test 2026 RMSE": comparison["test_rmse_m3s"].round(0),
        "Test 2026 MASE": comparison["test_mase"].round(2),
        "Test bias": comparison["test_bias_m3s"].round(0),
    }
)
st.dataframe(table, width="stretch", hide_index=True)
st.caption(
    "All values in m³/s except MASE (lower is better; below 1 beats the seasonal-naïve scale). "
    "Validation: 2024-01 to 2025-12 (24 months). Backtest: 108 monthly origins 2016-01 to 2024-12, "
    "h = 12, refit at every origin. Test: 2026-01 to 2026-11, 11 complete months "
    "(2026-12 incomplete on the 2026-12-21 vintage)."
)

# --- Metric charts ----------------------------------------------------------
chart_df = pd.DataFrame(
    {
        "Validation (2024–25)": comparison["validation_mae_m3s"].values,
        "Backtest (108 origins)": comparison["backtest_mae_m3s"].values,
        "Held-out test (2026)": comparison["test_mae_m3s"].values,
    },
    index=comparison["Model"].values,
)
left, right = st.columns(2)
with left:
    st.markdown("**MAE by model and evaluation (m³/s, lower is better)**")
    st.bar_chart(chart_df, x_label="Model", y_label="MAE (m³/s)")
with right:
    rmse_df = pd.DataFrame(
        {
            "Validation (2024–25)": comparison["validation_rmse_m3s"].values,
            "Backtest (108 origins)": comparison["backtest_rmse_m3s"].values,
            "Held-out test (2026)": comparison["test_rmse_m3s"].values,
        },
        index=comparison["Model"].values,
    )
    st.markdown("**RMSE by model and evaluation (m³/s, lower is better)**")
    st.bar_chart(rmse_df, x_label="Model", y_label="RMSE (m³/s)")

# --- Backtest error by horizon ---------------------------------------------
st.subheader("Backtest error by horizon")
horizon_mae = (
    backtest.groupby(["model", "h"])["abs_error"].mean().unstack("model").rename(columns=MODEL_NAMES)
)
horizon_mae.index.name = "Horizon (months)"
st.line_chart(horizon_mae, x_label="Horizon (months)", y_label="Mean absolute error (m³/s)")
st.caption(
    "Average absolute error over the 108 rolling origins at each forecast horizon (1–12 months). "
    "SARIMA stays below the seasonal-naïve baseline at every horizon."
)

# --- Diagnostics ------------------------------------------------------------
st.subheader("Diagnostics and figures")

figs = [
    ("fig_05_baseline_validation.png",
     "Baseline validation forecasts (origin 2023-12): seasonal naïve and random walk against actual 2024–2025 discharge."),
    ("fig_06_holdout_forecast.png",
     "24-month validation forecasts (2024-01 to 2025-12): SARIMA, ETS and seasonal naïve."),
    ("fig_07_backtest.png",
     "108-origin rolling backtest: MAE by model and error profile by horizon."),
    ("fig_11_test_2026.png",
     "Held-out 2026 test: actual discharge against the frozen forecasts."),
    ("fig_08_residual_diagnostics.png",
     "Residual diagnostics (training fit): time plot, ACF, histogram and Q-Q plot."),
]
for name, caption in figs:
    path = data_loader.figure_path(name)
    if path.exists():
        st.image(str(path), caption=caption, width=900)
    else:
        st.warning(f"Missing figure: results/figures/{name}")

with st.expander("Residual checks (training fit)"):
    st.markdown(
        """
- **Ljung-Box** (no remaining linear autocorrelation): p = 0.883 (lag 12), 0.227 (lag 24), 0.430 (lag 36) — no evidence of remaining autocorrelation.
- **Jarque-Bera** (normality): p ≈ 3e-70 — rejected. Residuals are right-skewed (0.83) with excess kurtosis 4.67.
- Consequence: Gaussian 95% intervals should be treated as a **minimum uncertainty band**, especially for flood-season peaks.
"""
    )

with st.expander("Frozen model selection and evaluation protocol"):
    st.markdown(data_loader.load_freeze_text())
