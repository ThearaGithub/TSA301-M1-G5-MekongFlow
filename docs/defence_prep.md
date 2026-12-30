# A4.2 Defence preparation — Group G05

Use this as the short-answer sheet for the individual defence. The first five questions are the ones directly from **“Defend Your Decisions”**; the rest are likely follow-ups.

Every member should be able to answer the five core questions for the whole project, then explain their own contribution with evidence from the repository.

---

## 1. The five core defence questions

### 1. Why did you choose this model?

We chose **SARIMA(1,0,0)(0,1,2)₁₂** because it had the lowest MAE and RMSE of the four models on validation, on the 108-origin backtest, and on the held-out 2026 test.

- Held-out 2026 test MAE: **3,715 m³/s**, against **4,891** for seasonal naïve and **5,024** for ETS.
- The order is parsimonious and follows the training-only ACF/PACF and AICc evidence.
- The EDA showed strong seasonality and no persistent trend, so a seasonal-difference model without a trend is appropriate.
- Residual Ljung-Box tests show no remaining linear autocorrelation at lags 12, 24 or 36.

### 2. How did you prevent data leakage?

We used a strict chronological protocol:

- **Exploration/training:** 1997-01 to 2023-12 only (324 months).
- **Validation:** 2024-01 to 2025-12 (24 months), using a fixed forecast from origin 2023-12.
- **Rolling backtest:** 108 origins from 2016-01 to 2024-12, refitting at each origin with orders held fixed.
- **Held-out test:** specification frozen before opening the 2026 outcomes; models refit on 1997-01 to 2025-12 only and scored once.
- **Same information:** all models use the same origin, target months, units and past information only.
- **No tuning on test:** the test result is reported honestly and is not used to change the model.
- **Complete-months rule:** a month enters the score only when every calendar day is present. December 2026 had 21 of 31 days, so the test uses 2026-01 to 2026-11.

### 3. What do your evaluation results mean?

SARIMA is consistently best across all three evaluations:

- **Validation MAE / RMSE:** 2,352 / 3,506 m³/s.
- **Backtest MAE / RMSE:** 3,253 / 5,274 m³/s across 108 origins.
- **Held-out test MAE / RMSE:** 3,715 / 5,085 m³/s.

Against seasonal naïve, SARIMA lowers MAE by **19 % on validation, 15 % on the backtest and 24 % on the 2026 test**.

The 2026 test was harder: SARIMA’s MASE rose from 0.72 on validation to 1.15 because 2026 had an extreme flood peak. SARIMA still ranked first, but it under-predicted August–September 2026. Residuals are right-skewed and fat-tailed, so the Gaussian 95 % intervals should be read as minimum-width uncertainty bands.

### 4. What was your individual contribution?

Use only your real work and point to your row in `docs/team_contributions.md` and the relevant commit/file.

- **Khon Sotheara (ThearaGithub):** data retrieval and checks, selected-cell verification, EDA, modelling notebooks 01–06, results, README and report compilation.
- **Khann Udomvirak (Khannudomvirak):** team leader; registration, proposal and model-selection review; Streamlit web app; stationarity and models section.
- **Cheang Youpheng (Youpheng70):** evaluation protocol review, 108-origin backtest, residual review, held-out test review.
- **Chea Sela (Zayn-Trippo):** forecast interpretation, decision use and limitations; repository guidance (`AGENTS.md`); presentation section on forecast and decisions.

### 5. What would you improve?

- Obtain **observed MRC Kratie gauge discharge** (station 014901) and validate GloFAS against gauged flows, especially in the dry season and at flood peaks.
- Add **upstream rainfall, dam-release or storage covariates** as exogenous inputs.
- Use **probabilistic forecast evaluation** and empirical/bootstrap intervals to reflect the fat-tailed residuals.
- Refresh the forecast monthly as new daily GloFAS values arrive, while keeping the frozen model specification.
- Clearly separate normal seasonal planning from extreme-flood prediction; an exceedance/GEV model may be better for extremes.

---

## 2. Likely extra questions

### Problem, data and scope

**What are you forecasting?**
Monthly mean Mekong River discharge at Kratie, Cambodia, in m³/s, 12 months ahead.

**What decision does it support?**
Flood-season preparedness, reservoir and dam release scheduling, and irrigation/fisheries planning along the Mekong and the Tonle Sap flood pulse.

**Why 12 months?**
One full monsoon cycle, and it matches the registered forecast horizon and annual planning decisions.

**Why monthly rather than daily?**
The target is monthly mean discharge. Monthly aggregation reduces short-term noise, matches the 12-month decision horizon, and gives 29 seasonal cycles for model estimation.

**Why GloFAS rather than the observed MRC gauge?**
The registered source is GloFAS; the MRC gauge requires a paid request that was still pending. We document the limitation that GloFAS is modelled discharge and has a low-flow bias.

**Why does the slide mention Copernicus if the dataset link is Open-Meteo?**
GloFAS v4 is the upstream dataset from the **Copernicus Emergency Management Service**. We access that same GloFAS field through the **Open-Meteo Flood API**. The API is the access route; Copernicus is the source attribution.

**Why this grid cell?**
The verified cell is **12.525°N, 105.975°E** for the request point 12.52°N, 105.96°E. It covers the main channel and floodplain beside Kratie town, has about **22 % visible water**, and has mean modelled discharge of about **12,230 m³/s** over 1997–2026. Cells directly over the east-bank channel near town return near-zero modelled discharge.

**Why does the data start in 1997 if GloFAS goes back further?**
The Open-Meteo Flood API returns nulls before 1997, so the usable record starts in 1997.

**How did you aggregate daily data to monthly?**
Each monthly value is the arithmetic mean of its daily values. The maximum absolute difference from a recomputation is below 1e-9 m³/s. There are no gaps or duplicate months.

**Why does the data stop in November 2026?**
The data vintage is 2026-12-21. December 2026 has only 21 of 31 days, so it is incomplete and excluded by the complete-months rule. The monthly CSV includes 2026-12, but it is not used for test scoring or the final fit.

**What are the main data limitations?**
GloFAS is modelled, not gauged; dry-season flows are lower than observed MRC flows; one grid cell may not represent the whole river reach; and extreme peaks are difficult to capture. There are no missing values or duplicates in the usable daily record.

### EDA and model choice

**What did the exploratory analysis show?**
Seasonality dominates: STL seasonal strength **0.880**, trend strength **0.055**. There is no persistent trend, discharge peaks around September and troughs around March, and seasonal differencing is needed.

**Why no trend term?**
The trend strength is only 0.055, and the time plot plus stationarity checks do not show a persistent trend. Adding a trend would fit noise.

**Why these SARIMA orders?**
ACF/PACF and training-only AICc point to one seasonal difference, one regular AR term and seasonal MA terms. The selected order is **SARIMA(1,0,0)(0,1,2)₁₂** with no trend: one AR term, no regular differencing or MA, seasonal differencing D = 1, and seasonal MA at lags 12 and 24.

**Why not ETS?**
ETS(A,N,A) was a valid candidate and worked, but it had higher validation, backtest and test errors than SARIMA. It is reported as a comparator, not hidden.

**Why not seasonal naïve?**
Seasonal naïve is the primary baseline: it carries the value from 12 months earlier forward. SARIMA beats it by 19 %, 15 % and 24 % MAE on validation, backtest and test, so the additional model adds value.

**Why include random walk?**
As a secondary reference to show how much seasonality matters. It performs very poorly because it ignores the seasonal cycle.

**Why not Prophet, LSTM or another ML model?**
With 359 monthly observations, a low-order interpretable model is more appropriate and reproducible. The project is benchmark-first: establish the baseline and a classical model before testing complexity.

**Why no transformation?**
There are no missing values or data errors to fix, and the extremes are meaningful flood events. Keeping the original m³/s scale makes interpretation direct. The fat-tailed residuals are acknowledged as a limitation rather than hidden by transformation.

**What does ETS(A,N,A) mean?**
Additive error, no trend, additive seasonality with period 12.

### Validation and evaluation

**What is the difference between validation and test?**
Validation (2024–2025) is used to compare and select models. The held-out test (2026 complete months) is used once, after freezing the selection, to evaluate the modelling procedure.

**What is a rolling-origin backtest?**
We refit the models at each of 108 monthly origins (2016-01 to 2024-12) and forecast 12 months ahead from each origin, scoring the same target months across models. It checks whether the validation result is robust over many origins.

**What is the difference between fixed-origin and rolling validation?**
Fixed-origin forecasts several steps from one starting point (our 24-month validation holdout from 2023-12). Rolling-origin refits and updates at many starting points. We use fixed-origin for the clean validation holdout and rolling-origin as a robustness check.

**What do MAE, RMSE, MASE and bias mean?**
- **MAE:** average absolute error in m³/s; lower is better.
- **RMSE:** square-root mean squared error; penalises large errors more than MAE.
- **MASE:** error scaled by the mean absolute 12-month difference of the estimation sample; below 1 beats the seasonal-naïve scale.
- **Bias:** mean actual minus forecast error; negative means under-prediction on average.

**Why did the 2026 test perform worse than validation?**
2026 had an exceptionally strong flood peak: observed August was **39,395 m³/s** and September **41,115 m³/s**, while SARIMA forecast **29,632** and **33,532**. The model under-predicted the peak and over-predicted the falling months. Test MASE rose to 1.15, but SARIMA still had the lowest MAE and RMSE.

**Did the 95 % interval cover the 2026 peak?**
Yes, the September 2026 interval was **24,906–42,159 m³/s**, and the observed 41,115 m³/s lies inside it. The point forecast was too low, but the uncertainty band covered the peak.

**Why did you not retune after seeing the 2026 test?**
Retuning on the test would use the test outcomes to choose the model, which is leakage. The protocol was frozen before opening the test, and a poor result is reported as a limitation rather than repaired on the test set.

**What would change the frozen decision?**
Only new information from 2027 onward, or a documented reviewer request recorded as a new dated protocol. A poor test score alone does not justify changing the frozen selection.

**What did the residual diagnostics show?**
Ljung-Box p-values are **0.883 (lag 12), 0.227 (24), 0.430 (36)** — no evidence of remaining linear autocorrelation. Jarque-Bera rejects normality (p ≈ **3 × 10⁻⁷⁰**), with skewness 0.83 and excess kurtosis 4.67. The model captures dependence but not extreme flood tails.

**Why is the residual non-normality important?**
Gaussian 95 % intervals assume normal errors. Fat tails and right skew mean extreme positive errors are more likely than a normal distribution suggests, so the intervals are minimum-width bands, not worst-case guarantees.

### Forecast and decisions

**What is the 2027 forecast?**
A near-normal seasonal year: March trough **740 m³/s** (95 % interval 0–11,559), September peak **35,353 m³/s** (24,520–46,186), and August **31,661 m³/s** (20,828–42,494). The long-run September mean is 32,892 m³/s.

**Why are the intervals wide and sometimes zero at the lower bound?**
Seasonal amplitude is large, and residuals are fat-tailed. Gaussian intervals can extend below zero, but discharge cannot be negative, so we truncate the lower bound at zero. The band is a minimum uncertainty band.

**Why does the 2027 forecast start at horizon step 2?**
The final fit origin is 2026-11 because December 2026 is incomplete. January 2027 is therefore step 2; the 12 months of 2027 are steps 2–13.

**How should a planner use the 2027 forecast?**
Use the seasonal shape for planning and the upper band as the prudent flood-preparedness ceiling — around **46,000 m³/s** in September. Treat it as a planning envelope, not a precise prediction of the actual peak day or flood extent.

**Can the model predict an extreme flood year like 2018 or 2026?**
No. It forecasts the normal seasonal shape, not rare extremes. For extreme risk, an exceedance or GEV model with upstream rainfall and dam information would be more appropriate.

**What happens if December 2026 is refreshed?**
The data can be refreshed, but the hardcoded 2026-11 origin/date assertions in notebooks 05–06 must be updated, all affected notebooks rerun, and all outputs/report/slides synced. The model specification would not change. The current 2026-12-21 vintage is internally consistent and documented.

### Reproducibility, team and limitations

**How can someone reproduce the results?**
From the repository root: install `requirements.txt`, run notebooks `01`–`06` in order, and optionally run `python src/fetch_glofas_openmeteo.py` to refresh the data. Notebook 05 takes about 3 minutes because of the 108-origin backtest. All raw and processed data, results and figures are committed.

**Where are the key evidence files?**
`README.md`, `docs/report.pdf`, `results/model_selection_freeze.md`, `results/model_comparison.csv`, `results/forecasts.csv`, all 12 figures in `results/figures/`, notebooks `01`–`06`, and `docs/team_contributions.md`.

**What are the main limitations?**
Modelled rather than gauged discharge; GloFAS dry-season low bias; extreme flood peaks under-predicted; fat-tailed residuals; univariate model without upstream rainfall/dam operations; short record (29 seasonal cycles); December 2026 incomplete on the current vintage.

**How was AI used?**
Generative AI helped write/debug code and draft documentation. Every reported number was recomputed from committed data and checked by the group; the group is responsible for the analysis and interpretation.

**How did you make the comparison fair?**
All four models were scored on identical origins, target months, units and information sets, using the same metrics and the same held-out period. No model received future information or test tuning.

**What is the biggest risk if someone uses this forecast?**
Treating the point forecast as a precise flood prediction. The 2026 under-prediction shows the model can miss extreme peaks, so operational use needs observed rainfall/upstream information and an explicit risk margin.

**Is there a web app, and what does it do?**
Yes. The optional Streamlit app in `app/` (commit `ff71900`) has six pages — Home, Data Explorer, EDA, Forecast, Model and About — and reads only the committed data, results and figures. The Forecast page refits the frozen SARIMA(1,0,0)(0,1,2)₁₂ live; origin 2026-11 with horizon 13 reproduces `results/forecasts.csv` exactly. The Model page shows the fitted coefficients and AIC/BIC. Run it with `streamlit run app/app.py` from the repo root. Deployment is optional and ungraded; the notebooks are the main evidence.

---

## 3. Quick file map

| If asked about… | Open/review |
|---|---|
| Whole project overview | `README.md`, `docs/report.pdf` |
| Approved topic and objective | `docs/project_proposal.md` |
| Data source, cell and quality | `data/README.md`, `src/fetch_glofas_openmeteo.py` |
| EDA, seasonality, ACF/PACF | `notebooks/project/01_data_exploration.ipynb` |
| Splits and leakage rules | `notebooks/project/02_data_preparation.ipynb`, `results/model_selection_freeze.md` |
| Baseline and models | `notebooks/project/03_baseline_forecasting.ipynb`, `notebooks/project/04_model_implementation.ipynb` |
| Validation, backtest, residuals, 2026 test | `notebooks/project/05_model_evaluation.ipynb`, `results/model_comparison.csv` |
| 2027 forecast and intervals | `notebooks/project/06_final_forecast.ipynb`, `results/forecasts.csv` |
| Presentation flow and Q&A | `presentation/TSA301-M1-G5-MekongFlow_Slides.pptx`, `presentation/Speaker_Script.md` |
| Streamlit web app and tech stack | `app/`, README section "Streamlit web app", `docs/report.pdf` appendix, slide 26 |
| Team contributions | `docs/team_contributions.md` |
