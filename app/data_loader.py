"""Cached data access and live SARIMA refitting for the Streamlit app.

The app only reads files that already exist in the repository
(data/raw, data/processed, results). It never writes to them.
"""
from __future__ import annotations

import json
import warnings

import numpy as np
import pandas as pd
import streamlit as st
from statsmodels.tsa.statespace.sarimax import SARIMAX

import config


# ---------------------------------------------------------------------------
# Raw and processed data
# ---------------------------------------------------------------------------
@st.cache_data(show_spinner=False)
def load_raw_daily() -> pd.Series:
    """Daily modelled discharge from the raw Open-Meteo JSON (nulls dropped)."""
    raw = json.loads(config.RAW_DAILY_PATH.read_text(encoding="utf-8"))
    daily = pd.DataFrame(
        {
            "date": pd.to_datetime(raw["daily"]["time"]),
            "q": raw["daily"]["river_discharge"],
        }
    ).dropna(subset=["q"])
    daily = daily.set_index("date")["q"].sort_index()
    return daily


@st.cache_data(show_spinner=False)
def raw_metadata() -> dict:
    """Header information of the raw daily API response."""
    raw = json.loads(config.RAW_DAILY_PATH.read_text(encoding="utf-8"))
    times = pd.to_datetime(raw["daily"]["time"])
    values = pd.Series(raw["daily"]["river_discharge"], dtype="float64")
    return {
        "latitude": raw.get("latitude"),
        "longitude": raw.get("longitude"),
        "requested_latitude": raw.get("latitude"),
        "time_start": times.min(),
        "time_end": times.max(),
        "n_days_total": len(times),
        "n_days_valid": int(values.notna().sum()),
        "n_days_null": int(values.isna().sum()),
        "unit": raw.get("daily_units", {}).get("river_discharge", "m³/s"),
    }


@st.cache_data(show_spinner=False)
def load_monthly() -> pd.DataFrame:
    """Full processed monthly table (includes the partial final month)."""
    df = pd.read_csv(config.MONTHLY_PATH, parse_dates=["date"])
    df["date"] = pd.to_datetime(df["date"]).dt.to_period("M").dt.to_timestamp()
    df = df.sort_values("date").reset_index(drop=True)
    return df


@st.cache_data(show_spinner=False)
def complete_months() -> pd.DatetimeIndex:
    """Months whose raw daily record covers every calendar day of the month."""
    daily = load_raw_daily()
    counts = daily.groupby(daily.index.to_period("M")).size()
    months = [p.to_timestamp() for p in counts.index if counts[p] == p.days_in_month]
    return pd.DatetimeIndex(sorted(months))


@st.cache_data(show_spinner=False)
def load_complete_series() -> pd.Series:
    """Monthly series restricted to complete months (used for fitting/scoring)."""
    df = load_monthly().set_index("date")["discharge_m3s"].asfreq("MS")
    months = complete_months()
    return df.loc[df.index.isin(months)]


@st.cache_data(show_spinner=False)
def load_split_record() -> dict:
    return json.loads(config.SPLIT_RECORD_PATH.read_text(encoding="utf-8"))


# ---------------------------------------------------------------------------
# Results produced by the notebooks
# ---------------------------------------------------------------------------
@st.cache_data(show_spinner=False)
def load_model_comparison() -> pd.DataFrame:
    return pd.read_csv(config.MODEL_COMPARISON_PATH)


@st.cache_data(show_spinner=False)
def load_forecasts() -> pd.DataFrame:
    df = pd.read_csv(config.FORECASTS_PATH, parse_dates=["month"])
    return df


@st.cache_data(show_spinner=False)
def load_backtest_errors() -> pd.DataFrame:
    df = pd.read_csv(config.BACKTEST_ERRORS_PATH, parse_dates=["origin", "target_month"])
    return df


@st.cache_data(show_spinner=False)
def load_val_predictions() -> pd.DataFrame:
    df = pd.read_csv(config.VAL_PREDICTIONS_PATH, parse_dates=["origin", "target_month"])
    return df


@st.cache_data(show_spinner=False)
def load_freeze_text() -> str:
    return config.FREEZE_PATH.read_text(encoding="utf-8")


@st.cache_data(show_spinner=False)
def fit_final_sarima() -> dict:
    """Fit the frozen SARIMA spec on all complete months and return estimates."""
    y = load_complete_series()
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        fit = SARIMAX(
            y,
            order=config.MODEL_ORDER,
            seasonal_order=config.MODEL_SEASONAL_ORDER,
            trend="n",
        ).fit(disp=False)
    params = pd.DataFrame(
        {
            "term": list(fit.params.index),
            "estimate": fit.params.to_numpy(),
            "std_error": fit.bse.to_numpy(),
            "z": fit.tvalues.to_numpy(),
            "p_value": fit.pvalues.to_numpy(),
        }
    )
    return {
        "params": params,
        "nobs": int(fit.nobs),
        "aic": float(fit.aic),
        "bic": float(fit.bic),
        "llf": float(fit.llf),
    }


# ---------------------------------------------------------------------------
# Live model refit (interactive forecast page)
# ---------------------------------------------------------------------------
@st.cache_data(show_spinner=False)
def run_sarima_forecast(origin: str, horizon: int) -> pd.DataFrame:
    """Refit the frozen SARIMA specification on data up to `origin` and forecast.

    Uses only complete months up to the chosen origin, so nothing after the
    origin leaks into the forecast. The returned lower bound is truncated at 0.
    """
    y = load_complete_series()
    origin_ts = pd.Timestamp(origin)
    y_fit = y.loc[:origin_ts]
    if len(y_fit) < 24:
        raise ValueError("At least 24 complete months are needed to fit the model.")

    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        fit = SARIMAX(
            y_fit,
            order=config.MODEL_ORDER,
            seasonal_order=config.MODEL_SEASONAL_ORDER,
            trend="n",
        ).fit(disp=False)
        fc = fit.get_forecast(int(horizon))

    mean = np.asarray(fc.predicted_mean)
    ci = np.asarray(fc.conf_int(alpha=0.05))
    months = pd.date_range(origin_ts + pd.offsets.MonthBegin(1), periods=int(horizon), freq="MS")
    return pd.DataFrame(
        {
            "month": months,
            "forecast_m3s": mean,
            "lower_95_m3s": np.maximum(ci[:, 0], 0.0),
            "upper_95_m3s": ci[:, 1],
            "horizon_step": np.arange(1, int(horizon) + 1),
        }
    )


# ---------------------------------------------------------------------------
# Small formatting helpers
# ---------------------------------------------------------------------------
def fmt_month(ts) -> str:
    return pd.Timestamp(ts).strftime("%Y-%m")


def fmt_month_long(ts) -> str:
    return pd.Timestamp(ts).strftime("%B %Y")


def fmt_int(value: float) -> str:
    return f"{value:,.0f}"


def figure_path(name: str):
    return config.FIGURES / name
