"""Project information and paths for the MekongFlow Streamlit app."""
from pathlib import Path

# Repository root = parent of the app/ folder (works from any working directory).
ROOT = Path(__file__).resolve().parent.parent

DATA_RAW = ROOT / "data" / "raw"
DATA_PROCESSED = ROOT / "data" / "processed"
RESULTS = ROOT / "results"
FIGURES = RESULTS / "figures"

RAW_DAILY_PATH = DATA_RAW / "kratie_glofas_daily_openmeteo.json"
MONTHLY_PATH = DATA_PROCESSED / "kratie_glofas_monthly.csv"
MODEL_COMPARISON_PATH = RESULTS / "model_comparison.csv"
FORECASTS_PATH = RESULTS / "forecasts.csv"
SPLIT_RECORD_PATH = DATA_PROCESSED / "split_record.json"
BACKTEST_ERRORS_PATH = DATA_PROCESSED / "backtest_errors.csv"
VAL_PREDICTIONS_PATH = DATA_PROCESSED / "val_predictions.csv"
FREEZE_PATH = RESULTS / "model_selection_freeze.md"

PROJECT_TITLE = "MekongFlow"
PROJECT_ICON = "🌊"
PROJECT_SUBTITLE = "Monthly Mekong River discharge at Kratie, Cambodia"
PROJECT_DESCRIPTION = (
    "A 12-month-ahead forecast of monthly mean Mekong discharge at Kratie "
    "(GloFAS v4 grid cell 12.525°N, 105.975°E) using a SARIMA(1,0,0)(0,1,2)₁₂ model, "
    "benchmarked against ETS, a seasonal-naïve baseline and a random walk. "
    "Built for flood-season preparedness, reservoir release scheduling and "
    "irrigation/fisheries planning."
)

CLASS_NAME = "TSA301 – Time Series Analysis, Module 1"
GROUP = "Group G05"
TEAM_MEMBERS = [
    "Khann Udomvirak – Team leader; registration, proposal, model-selection review",
    "Khon Sotheara – Data retrieval and checks, EDA, modelling notebooks, README",
    "Cheang Youpheng – Evaluation protocol, backtest and residual review",
    "Chea Sela – Forecast interpretation, decision use and limitations",
]

DATA_SOURCE = (
    "GloFAS v4.0 reanalysis (Copernicus Emergency Management Service, "
    "DOI 10.24381/cds.a4fdd6b9) accessed through the Open-Meteo Flood API. "
    "Grid cell 12.525°N, 105.975°E (0.05°, ~5.5 km). "
    "Raw daily record: 1997-01-01 to 2026-12-21 (vintage 2026-12-21); "
    "monthly series: 1997-01 to 2026-12, 359 complete months to 2026-11."
)

MODEL_LABEL = "SARIMA(1,0,0)(0,1,2)₁₂"
MODEL_ORDER = (1, 0, 0)
MODEL_SEASONAL_ORDER = (0, 1, 2, 12)

TARGET = "discharge_m3s"
TARGET_UNIT = "m³/s"
TARGET_LABEL = "Monthly mean discharge (m³/s)"

PAGE_ICON = "🌊"
