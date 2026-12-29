import pandas as pd
import streamlit as st

import config
import data_loader

st.title("📊 Data Explorer")

monthly = data_loader.load_monthly()
complete = data_loader.load_complete_series()
months = data_loader.complete_months()
meta = data_loader.raw_metadata()
split = data_loader.load_split_record()

c1, c2, c3, c4 = st.columns(4)
c1.metric("Monthly rows", f"{len(monthly):,}", help="1997-01 to 2026-12; December 2026 is incomplete")
c2.metric("Complete months", f"{len(months):,}", help="Every calendar day present in the raw daily record")
c3.metric("Raw daily values", f"{meta['n_days_valid']:,}", help=f"{meta['time_start']:%Y-%m-%d} to {meta['time_end']:%Y-%m-%d}")
c4.metric("Missing / duplicate months", "0 / 0")

st.caption(
    f"Source: `data/processed/kratie_glofas_monthly.csv` · GloFAS v4 cell "
    f"{meta['latitude']:.3f}°N, {meta['longitude']:.3f}°E · target `discharge_m3s` in m³/s"
)

# --- Interactive time-series chart -----------------------------------------
st.subheader("Monthly mean discharge over time")
range_choice = st.radio(
    "Period",
    ["Full record (1997–2026)", "Last 10 complete years", "Last 5 complete years", "Last 24 complete months"],
    horizontal=True,
)
end = months.max()
if range_choice.startswith("Full"):
    start = complete.index.min()
elif "10" in range_choice:
    start = end - pd.DateOffset(years=10) + pd.DateOffset(months=1)
elif "5" in range_choice:
    start = end - pd.DateOffset(years=5) + pd.DateOffset(months=1)
else:
    start = end - pd.DateOffset(months=23)
view = complete.loc[start:end]
st.line_chart(view.rename("Discharge (m³/s)"), x_label="Month", y_label="m³/s")
st.caption(f"Showing {len(view)} complete months ({view.index.min():%Y-%m} to {view.index.max():%Y-%m}).")

# --- Split record -----------------------------------------------------------
st.subheader("Chronological data splits")
rows = []
labels = {
    "train": "Training",
    "validation": "Validation",
    "test": "Test (held out)",
}
for key in ("train", "validation", "test"):
    part = split.get(key, {})
    rows.append(
        {
            "Split": labels[key],
            "Start": part.get("start"),
            "End": part.get("end"),
            "Months": part.get("n"),
            "Notes": part.get("status", "used for exploration / model selection"),
        }
    )
st.dataframe(pd.DataFrame(rows), width="stretch", hide_index=True)
st.caption(
    "Leakage safeguard: notebook 01 explores 1997-01 to 2023-12 only; notebooks 02–04 load "
    "no month after 2025-12; the frozen selection is scored once on complete months of 2026."
)

# --- Statistics and climatology --------------------------------------------
left, right = st.columns(2)
with left:
    st.subheader("Summary statistics (complete months, m³/s)")
    stats = complete.describe().to_frame(name="discharge_m3s").round(1)
    stats.index = [i.capitalize() for i in stats.index]
    st.dataframe(stats, width="stretch")

    st.subheader("Annual means and extremes")
    annual = (
        complete.groupby(complete.index.year)
        .agg(mean="mean", max="max", min="min")
        .rename_axis("Year")
        .round(0)
    )
    st.dataframe(annual.tail(10), width="stretch")
    st.caption("Showing the last 10 complete years.")

with right:
    st.subheader("Seasonal cycle")
    clim = complete.groupby(complete.index.month).agg(["mean", "min", "max"])
    clim.index = [pd.Timestamp(2024, m, 1).strftime("%b") for m in clim.index]
    clim.columns = ["Mean", "Min", "Max"]
    st.bar_chart(clim["Mean"].rename("Mean discharge (m³/s)"), x_label="Month", y_label="m³/s")
    st.caption("Long-run monthly mean over all complete months (discharge peaks in September).")

    with st.expander("Raw daily API response (GloFAS v4 / Open-Meteo)"):
        st.write(
            {
                "Returned grid cell": f"{meta['latitude']:.3f}°N, {meta['longitude']:.3f}°E",
                "Unit": meta["unit"],
                "Requested range": f"{meta['time_start']:%Y-%m-%d} to {meta['time_end']:%Y-%m-%d}",
                "Days returned": f"{meta['n_days_total']:,}",
                "Days with a value": f"{meta['n_days_valid']:,}",
                "Days null (before 1997)": f"{meta['n_days_null']:,}",
            }
        )

# --- Data table -------------------------------------------------------------
st.subheader("Monthly data table")
n_rows = st.selectbox("Rows to show", [12, 24, 60, len(monthly)], index=1,
                      format_func=lambda n: f"Last {n}" if n == 12 or n == 24 or n == 60 else "All rows")
table = monthly.tail(int(n_rows)).copy()
table["complete_month"] = table["date"].isin(months)
table["date"] = table["date"].dt.strftime("%Y-%m-%d")
table["discharge_m3s"] = table["discharge_m3s"].round(1)
st.dataframe(table, width="stretch", hide_index=True)
st.caption(
    "`complete_month = False` marks the partial final month (e.g. 2026-12 has 21 of 31 daily values): "
    "it is kept in the monthly file but excluded from test scoring and from the model fit."
)
st.download_button(
    "Download monthly CSV",
    monthly.to_csv(index=False).encode("utf-8"),
    file_name="kratie_glofas_monthly.csv",
    mime="text/csv",
)
