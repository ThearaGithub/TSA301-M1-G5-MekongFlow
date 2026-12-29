import pandas as pd
import streamlit as st

import config
import data_loader

st.title("🔍 Exploratory Data Analysis")

st.info(
    "All exploration below uses the **training period 1997-01 to 2023-12 only** "
    "(324 months, notebook 01), so validation, test and future values cannot leak into "
    "modelling choices. Complete monthly data is shown on the Data Explorer and Forecast pages."
)

train = data_loader.load_complete_series()
train = train.loc[:"2023-12-01"]

# --- Interactive training-period seasonal profile --------------------------
st.subheader("Seasonal profile (training period)")
clim = train.groupby(train.index.month).agg(["mean", "median", "min", "max"])
clim.index = [pd.Timestamp(2024, int(m), 1).strftime("%b") for m in clim.index]
clim.columns = ["Mean", "Median", "Minimum", "Maximum"]
st.line_chart(clim[["Mean", "Median", "Maximum", "Minimum"]], x_label="Month", y_label="m³/s")
st.caption(
    f"Training period {train.index.min():%Y-%m} to {train.index.max():%Y-%m} — "
    "seasonality dominates: seasonal strength 0.880 vs trend strength 0.055 (STL)."
)

# --- Notebook figures -------------------------------------------------------
st.subheader("Notebook 01 figures")


def show_figure(filename: str, caption: str, width: int = 900) -> None:
    path = data_loader.figure_path(filename)
    if path.exists():
        st.image(str(path), caption=caption, width=width)
    else:
        st.warning(f"Missing figure: results/figures/{filename}")


show_figure(
    "fig_01_series_train.png",
    "Monthly mean discharge at Kratie, training period 1997–2023: strong monsoon seasonality, "
    "no persistent trend.",
)
show_figure(
    "fig_02_annual_train.png",
    "Annual means and extremes, training period: annual means are fairly stable while peak "
    "flood magnitudes vary from year to year.",
)
show_figure(
    "fig_03_seasonality_train.png",
    "Seasonal cycle and monthly distribution: August–October carry the flood peak; "
    "March–April are the low-flow months.",
)
show_figure(
    "fig_04_stl_train.png",
    "STL decomposition of the training series: seasonality explains most of the variation; "
    "the trend component is small.",
)
show_figure(
    "fig_05_acf_pacf_train.png",
    "ACF and PACF of the level and seasonally differenced series: the slow seasonal decay "
    "motivates seasonal differencing (D = 1) and the SARIMA(1,0,0)(0,1,2)₁₂ order.",
)

st.subheader("Study area")
map_path = data_loader.figure_path("fig_00_kratie_cell_map.png")
if map_path.exists():
    st.image(
        str(map_path),
        caption="Selected GloFAS grid cell 12.525°N, 105.975°E (0.05°) covering the Mekong main "
                "channel and floodplain beside Kratie town. Imagery © Esri, Maxar, Earthstar "
                "Geographics; GloFAS v4 via Open-Meteo.",
        width=800,
    )
