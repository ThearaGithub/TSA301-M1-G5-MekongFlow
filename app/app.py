"""
MekongFlow – Streamlit web app.

Run from the repository root:

    streamlit run app/app.py
"""
import streamlit as st

import config
import data_loader

st.set_page_config(
    page_title=f"{config.PROJECT_TITLE} – Kratie discharge forecast",
    page_icon=config.PROJECT_ICON,
    layout="wide",
)

with st.sidebar:
    st.markdown(f"### {config.PROJECT_ICON} {config.PROJECT_TITLE}")
    st.caption(config.PROJECT_SUBTITLE)
    st.divider()
    try:
        months = data_loader.complete_months()
        daily = data_loader.load_raw_daily()
        st.markdown(
            f"**Data vintage**  \n"
            f"Daily record ends {daily.index.max():%Y-%m-%d}  \n"
            f"Complete months: {len(months)} ({months.min():%Y-%m} to {months.max():%Y-%m})"
        )
    except Exception as exc:  # pragma: no cover - shown to the user
        st.error(f"Could not read project data: {exc}")
    st.divider()
    st.caption(
        "GloFAS v4 reanalysis via Open-Meteo Flood API · "
        "TSA301 Module 1 · Group G05"
    )

pages = [
    st.Page("views/home.py", title="Home", icon="🏠", default=True),
    st.Page("views/data_explorer.py", title="Data Explorer", icon="📊"),
    st.Page("views/eda.py", title="EDA", icon="🔍"),
    st.Page("views/forecast.py", title="Forecast", icon="🔮"),
    st.Page("views/model_performance.py", title="Model", icon="📈"),
    st.Page("views/about.py", title="About", icon="ℹ️"),
]
st.navigation(pages).run()
