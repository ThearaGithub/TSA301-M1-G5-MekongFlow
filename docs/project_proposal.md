# A3.1 — Project proposal

- **Group and team members:** G05 — Khann Udomvirak (team leader), Khon Sotheara, Cheang Youpheng, Chea Sela
- **Project title:** Forecasting monthly Mekong River discharge at Kratie, Cambodia, with SARIMA and exponential smoothing against a seasonal-naïve baseline
- **Problem and intended decision-maker:** River and flood planners, reservoir operators, and irrigation and fisheries planners along the Mekong and the Tonle Sap flood pulse.
- **Why a forecast is useful:** The Mekong flood pulse at Kratie drives Tonle Sap inflow and downstream river levels. A 12-month-ahead monthly discharge forecast with an uncertainty range gives planners an input for flood-season preparedness, reservoir and dam release scheduling, and irrigation and fisheries planning. The forecast adds value only if it beats a simple seasonal-naïve reference, so that comparison is the core test of the project.
- **Target variable and units:** Monthly mean river discharge at Kratie, in m³/s (m3/s).
- **Time index and frequency:** Monthly observations on a month-start index (first day of each month). Daily GloFAS discharge is aggregated to monthly means of the daily values.
- **Forecast horizon (periods and meaning):** 12 months, one full monsoon cycle. A new 12-month forecast can be issued each month as new observations arrive.
- **Dataset source, licence, time span, observation count:**
  - Source: Copernicus Emergency Management Service GloFAS v4.0 reanalysis (`cems-glofas-historical`, DOI 10.24381/cds.a4fdd6b9), dataset page https://ewds.climate.copernicus.eu/datasets/cems-glofas-historical. Free Copernicus licence, registration and CDS API key required.
  - Registered extraction cell (official): main Mekong channel at Kratie, 12.475–12.525°N, 106.025–106.050°E (request snapped to the cell centred at about 12.525°N, 105.925°E for the interim series).
  - Interim series used for the current notebooks: Open-Meteo Flood API read of the same GloFAS v4 field at 12.525°N, 105.925°E (neighbouring main-channel cell, about 7 km west of Kratie town; the cell nearest the town centre is a tributary carrying only about 4 m³/s and is not used).
  - Time span and count: 1997-01 to 2025-12, 348 complete monthly values (the daily API returns nulls before 1997; the raw request starts 1984).
  - Observed validation source (pending access): MRC Data Portal, Kratie discharge station 014901, https://portal.mrcmekong.org (paid request, USD 2.50).
- **Data quality checks and initial plot(s):** See `notebooks/project/01_data_exploration.ipynb`. Checks show 348 complete months, no duplicate months, no missing months, and monthly values equal to the mean of their daily values (maximum absolute difference below 1e-9 m³/s). Initial plots: time plot, annual mean and extremes, monthly climatology and distribution, STL decomposition, ACF/PACF and stationarity tests (ADF, KPSS).
- **Initial observations and risks:**
  - Seasonality dominates: the monsoon peak is around September and the trough around March, with seasonal strength about 0.9 versus trend strength below 0.1. There is no persistent trend.
  - A seasonal-naïve baseline will be hard to beat; the model comparison must be honest and aligned.
  - GloFAS is modelled discharge at one grid cell. Low-flow magnitudes are lower than gauged Kratie dry-season flows, so absolute dry-season values are treated as modelled, not gauged. The seasonal shape and year-to-year ordering are what the project forecasts.
  - Residuals are right-skewed and fat-tailed, so prediction intervals will be wide and should not be presented as guarantees.
- **Tentative baseline and model candidates (revise as you learn):** Baseline: seasonal naïve (lag 12), with a random walk as a secondary reference. Candidate learned models (A3.2): simple exponential smoothing (SES) as the taught starting method, then exponential smoothing with additive seasonality (ETS) and SARIMA(p,d,q)(P,1,Q)₁₂ with orders justified from ACF/PACF. A3.2 does not require SARIMA; it is added once justified by the data and the lessons.
- **Team roles and next steps:** See `docs/team_contributions.md`. Next: complete A3.2 notebooks 02–04 (split, baseline, one additional taught model, preliminary validation) by 25 December.
- **Repository URL:** https://github.com/ThearaGithub/TSA301-M1-G5-MekongFlow

## Topic registration (17 Dec)

- **Preferred topic and category:** Forecasting monthly Mekong River discharge at Kratie, Cambodia, using SARIMA and exponential smoothing — Water resources
- **Preferred dataset link:** https://ewds.climate.copernicus.eu/datasets/cems-glofas-historical
- **Alternative topic, category and dataset link:** Forecasting monthly Tonle Sap Lake water level, Cambodia, from satellite altimetry — Water resources — https://dahiti.dgfi.tum.de/en/103/
- **Target / frequency / horizon / intended decision for each:**
  - Preferred: monthly mean river discharge (m³/s), monthly, 12 months, flood-season preparedness and reservoir/dam release scheduling, irrigation and fisheries planning.
  - Alternative: monthly lake water level (m), monthly, 12 months, flood and fisheries planning around the Tonle Sap.
- **Duplicate check (registration list):** Other groups' rows checked before submission; no duplicate dataset, target and objective combination; category capacity (maximum two groups) checked.
- **Approval status:** **Approved** (lecturer feedback: "Approved. Extract historical discharge data for Kratie, document the selected geographical coordinates, aggregate daily observations into monthly means, and compare forecasting models against a seasonal naïve baseline.")
- **Final test dates reserved before model-selection EDA:**
  - Training: 1997-01 to 2023-12 (324 months) — model fitting, order selection and exploratory analysis.
  - Validation: 2024-01 to 2025-12 (24 months) — model comparison and selection.
  - Final test: 2026-01 to 2026-12 (12 months) — held-out actuals, not used for model selection. The 2026 forecast generated from data to 2025-12 is evaluated once on these actuals after the selection is frozen.

## Topic suggestions (Guide v9)
| Category | Example targets |
|---|---|
| Agricultural markets | Rice, cassava, pepper or vegetable prices |
| Crop production | Harvest volume or crop yield |
| Weather and climate | Temperature, rainfall, humidity |
| Smart farming and irrigation | Soil moisture, irrigation demand, greenhouse temperature |
| Energy | Electricity demand, solar generation, building power |
| Water resources | Water consumption, river level, reservoir inflow |
| Retail and e-commerce | Sales, demand, order volume |
| Transportation | Traffic counts, bus ridership, passenger volume |
| Environment | PM2.5, air quality index, waste collection |
| Tourism and hospitality | Visitor arrivals, hotel occupancy |
| Finance and economics | Exchange rates, inflation index, commodity prices |
| Public services and health | Permitted aggregate clinic visits or service demand |

Other suitable topics are welcome. Maximum two groups per category; no substantially identical dataset, target and objective combinations. Submit preferred and alternative topics by 17 Dec via the lecturer-announced registration channel. Target approval: 18 Dec. Pending groups may inspect data and set up GitHub, but should not finalize topic or models until approval. If still pending at A3.1, submit the best candidate and flag its status.
