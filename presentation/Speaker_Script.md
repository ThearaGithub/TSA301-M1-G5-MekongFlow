# TSA301 M1 · Group G05 · Speaker script

**Project:** Forecasting monthly Mekong discharge at Kratie with SARIMA and exponential smoothing
**Deck:** `TSA301-M1-G5-MekongFlow_Slides.pptx`, 17 main slides + 9 appendix slides
**Total time:** 12 minutes presenting + Q&A
**Format:** 4 speakers, 3 minutes each, in this order

| # | Speaker | Slides | Clock |
|---|---|---|---|
| 1 | **Theara** (Khon Sotheara) | 1–7 | 0:00 – 3:00 |
| 2 | **Udomvirak** (Khann Udomvirak) | 8–10 | 3:00 – 6:00 |
| 3 | **Youpheng** (Cheang Youpheng) | 11–13 | 6:00 – 9:00 |
| 4 | **Sela** (Chea Sela) | 14–17 | 9:00 – 12:00 |

---

## How to use this script

1. The full script is also in the **speaker notes** of every slide. Open PowerPoint → **View → Notes Page**, or use Presenter View.
2. The script is written to be **spoken**, not read word for word. Learn the first and last sentence of your section, then talk to the slide.
3. Each section is about **390 spoken words ≈ 3 minutes** at a calm pace (130 words per minute). Youpheng's section is slightly longer because it now includes the held-out 2026 test; drop the `[optional]` sentences if you run over.
4. The clock is cumulative. If a speaker runs over, the next speaker absorbs it by dropping the bracketed `[optional]` sentences.
5. Never read a number that is not on the slide. Where the script rounds a figure on purpose ("19 percent", "about 24,500 to 46,200", "about 35,300"), the exact value is on the slide, in `results/model_comparison.csv`, or in the appendix; keep the rounded form and do not read decimals aloud.
6. Forecast origin: the Open-Meteo GloFAS series was refreshed on 2026-12-21. December 2026 is incomplete (21 of 31 days), so the final fit uses 359 complete months (1997-01 to 2026-11) and the forecast covers 2027. If you re-run `notebooks/project/06_final_forecast.ipynb` after 1 January 2027, December becomes complete and the 2027 numbers change slightly; update slides 14, 15, 17 and this script before presenting.

### If you are running late
- Theara: drop the third bullet on slide 6 (peak-height point) or shorten the map commentary on slide 5.
- Udomvirak: drop the last sentence of slide 9 (the lag-24 explanation).
- Youpheng: drop the heuristic-initialisation sentence on slide 12 and the last two sentences about over-predicted months.
- Sela: drop the fourth limitation on slide 16.

### If you are running early
- Add the numbers cheat sheet detail from the appendix, or take one question before moving on.

---


## 1. Theara, slides 1–7 (0:00 – 3:00)

### Slide 1. Title (0:00)

> Good morning everyone. We are Group 5: Khann Udomvirak, Cheang Youpheng, Chea Sela, and I am Khon Sotheara.
>
> Our project forecasts monthly Mekong River discharge at Kratie, Cambodia, twelve months ahead. We compare SARIMA and exponential smoothing against two naive benchmarks, because a forecast only earns its place if it beats "same month last year".

*Delivery: stand still, no clicking yet. This is the only slide where you talk before advancing.*

### Slide 2. Roadmap (0:00:25)

> Here is the plan: I set up the problem and the data, Udomvirak takes the method, Youpheng the results, and Sela the forecast.

*Delivery: five seconds, then move. Do not read the table aloud.*

### Slide 3. One gauge that summarises the upper Mekong (0:00:35)

> Why Kratie? It is the reference gauge on the main stem upstream of Phnom Penh, before the river splits into the Tonle Sap and the delta. Almost all the water that arrives in Cambodia passes this one gauge, so a single series summarises the whole upper catchment.
>
> Three decisions depend on it. Flood-season preparedness. Dam and reservoir release scheduling. Irrigation and fisheries planning around the Tonle Sap flood pulse.
>
> And look at the scale in the training years. August 2018: 50,762 cubic metres per second. March 2020: 372. A factor of 136 in the same river, with a mean near 12,100.

*Delivery: point at the 50,762 and the 372 tiles. Pause after "factor of 136".*

### Slide 4. GloFAS data (0:01:05)

> Our data is GloFAS version 4, the Copernicus global flood awareness reanalysis, accessed through the Open-Meteo Flood API. It is modelled discharge on a 0.05-degree grid, about five kilometres, daily. The API returns values from 1997 onward, so our usable record starts in 1997.
>
> We take the GloFAS grid cell on the main channel beside Kratie town and average daily values to monthly means. The series has 360 monthly rows, January 1997 to December 2026. We use 359 complete months, January 1997 to November 2026, with no gaps, no duplicates, and every monthly value is the mean of its daily values. December 2026 has only 21 of 31 days on the forecast date, so it is excluded. The exploration, validation and model selection used only data to December 2025.
>
> One honesty point. GloFAS is modelled, not gauged. Dry-season levels run lower than the real MRC gauge at Kratie, so we trust the seasonal shape and the year-to-year ordering, not the absolute dry-season numbers. That caveat is written into the data README and the notebooks.

*Delivery: the "honesty point" box is the most important part of your section. Slow down for it.*

### Slide 5. The study cell at Kratie (0:01:45)

> This is the actual GloFAS grid cell behind the series. The green box is the 0.05-degree cell centred at 12.525 degrees north, 105.975 degrees east, about five and a half kilometres across. It sits on the Mekong main channel and floodplain right beside Kratie town, shown by the white dot.
>
> We checked candidate cells against satellite imagery and OpenStreetMap water. This cell is about 22 percent visible water once islands and sandbars are excluded, and its mean GloFAS discharge is about 12,230 cubic metres per second over 1997 to 2026. Cells directly east of the town centre return near-zero modelled discharge, under one percent of the main-stem flow, so this is the highest-water cell that actually carries the main river.

*Delivery: point at the green cell, then at Kratie town. This answers the lecturer's request to document the selected coordinates. Keep it under 30 seconds.*

### Slide 6. A stable twelve-month cycle, no trend (0:02:15)

> Here is the series in the training period, 1997 to 2023. Mean flow is about 12,000 cubic metres per second; the range is enormous.
>
> Three things stand out. The twelve-month cycle dominates completely. There is no persistent trend across twenty-seven years. And the year-to-year variation sits in the height of the flood peak, not in the timing; the river peaks every August or September, without fail.

*Delivery: trace one monsoon cycle with your hand. Do not read the axis.*

### Slide 7. Seasonality is the whole story (0:02:40)

> The seasonality is the story. September averages 32,532 cubic metres per second and carries 22.4 percent of the annual flow. March averages 1,149 and carries less than one percent.
>
> STL puts seasonal strength at 0.880, very strong, and trend strength at 0.055. That single fact drives the whole method: the model has to capture the season, and it does not need to chase a trend.
>
> Udomvirak will show how that becomes a model.

*Delivery: hand over with eye contact to Udomvirak, then sit down. Do not linger on the slide.*

---


## 2. Udomvirak, slides 8–10 (3:00 – 6:00)

### Slide 8. Stationarity and the orders it implies (3:00)

> Thank you, Theara.
>
> First question: is the series stationary? The ADF and KPSS tests agree at every level. The level series is stationary in the mean, and so is the seasonally differenced series. Both tests, both directions, same answer.
>
> We still take one seasonal difference. That is deliberate: the seasonal pattern is so strong that a model without it would be badly biased.
>
> Look at the right. The ACF decays slowly with spikes at lag 12 and 24. After seasonal differencing the seasonal spike is gone, and the lag-1 autocorrelation is 0.411. That gives us the structure at the bottom: no regular differencing, one seasonal difference, one autoregressive term, and seasonal moving-average terms.

*Delivery: the bottom bar is your summary. Say it while pointing at it.*

### Slide 9. SARIMA selection (3:50)

> We fitted six candidate SARIMAs on the training sample and ranked them by AICc. The winner is SARIMA(1,0,0)(0,1,2) with twelve-month seasonality, and no trend term.
>
> Now, an honest point about the table. The top three differ by about 1.6 AICc points. That is not real evidence; it is noise. So we chose on parsimony, not on the third decimal. Anyone can reproduce the ranking from notebook 04.
>
> The coefficients on the right are all significant. The AR term is 0.496. The seasonal MA term at lag 12 is minus 0.779, which absorbs the monsoon. There is also a smaller term at lag 24, because seasonal differencing leaves a two-year echo. And no trend: trend strength was 0.055, so a trend term would be fitting noise.

*Delivery: this slide is the one a marker will probe. Know that AICc differences under about 2 are not meaningful.*

### Slide 10. ETS, benchmarks, protocol (4:35)

> For exponential smoothing we compared four variants on the training sample and chose ETS(A,N,A): additive error, no trend, additive seasonality. Alpha is 0.18, so it updates slowly, and gamma is essentially zero, so the seasonal pattern is treated as fixed.
>
> One warning, in the amber box. AICc is not comparable across SARIMA and ETS, because the two likelihoods are defined differently. So we never rank across families with AICc. We rank on forecast error, which is the next section.
>
> The protocol is on the right. Train on 1997 to 2023 and hold out 2024 and 2025: twenty-four months the models never see. Then a rolling-origin backtest: 108 monthly origins from January 2016 to December 2024, twelve months ahead from each, refitting both models every time. That is 5,184 forecast errors. The model was frozen before we opened the test period: 2026-01 to 2026-11, eleven complete months, scored once. Metrics are MAE, RMSE and MASE, with MASE scaled by the in-sample seasonal-naive error. And we always compare against two benchmarks: seasonal naive and a random walk.
>
> Youpheng has the results.

*Delivery: "refitting at every origin" is the detail that earns credibility. Say it clearly.*

---


## 3. Youpheng, slides 11–13 (6:00 – 9:00)

### Slide 11. Holdout (6:00)

> Thank you.
>
> Start with the holdout: 2024 and 2025, years the models never saw. SARIMA has the lowest MAE at 2,352 cubic metres per second. ETS is next at 2,756. Seasonal naive is 2,911. And a random walk is hopeless at 11,237, which is a useful reminder of why we need a model at all.
>
> SARIMA is 19 percent better than seasonal naive. The plot shows why: 2024 was a low-flow year, 2025 recovered, and SARIMA tracks the shape of both.
>
> Two things I will not oversell. First, both real models under-forecast on average, with a bias of plus 1,234 for SARIMA. Second, the shaded interval is wide. That is not a defect in the plot; it is the actual uncertainty.

*Delivery: "which is a useful reminder of why we need a model at all" is the line that lands. Pause after it.*

### Slide 12. 108-origin backtest and the 2026 test (6:50)

> One holdout is one draw, so we backtested. 108 origins, twelve months ahead from each, refitting at every origin.
>
> The ranking is the same and the gaps are wider. SARIMA 3,253. ETS 3,749. Seasonal naive 3,813. Random walk 12,946. SARIMA beats seasonal naive by about 15 percent, now averaged over 5,184 errors rather than 24.
>
> The right-hand panel is the interesting part. SARIMA is flat across all twelve horizons. ETS degrades as the horizon grows and is actually worse than seasonal naive by month four. So the choice is not close, and it is not an artefact of one year.
>
> We also stress-tested a choice that looked arbitrary. If we initialise ETS heuristically instead of estimating the states, its MAE improves to 3,577, better, but still behind SARIMA. The ranking survives.
>
> Then we tested the frozen selection once on 2026, January to November, the eleven complete months. SARIMA again had the lowest MAE: 3,715, against 4,891 for seasonal naive and 5,024 for ETS. The random walk was 10,589. So the ranking holds on unseen data. The absolute error is larger than in validation, because 2026 had a very strong flood peak: August 39,395 and September 41,115 cubic metres per second. SARIMA forecast 29,632 for August and 33,532 for September, so it under-predicted the peak and over-predicted the falling months. Its test MASE is 1.15. That is the honest result, and we did not retune on it.

*Delivery: the flat-versus-degrading lines are the visual argument. Point at them. For the 2026 test, slow down on "we did not retune on it".*

### Slide 13. Residual diagnostics (7:50)

> Finally, the residuals from the training fit. If the model has captured the structure, what is left should be white noise.
>
> Ljung–Box gives p equal to 0.883 at lag 12, 0.227 at 24, and 0.430 at 36. We cannot reject white noise at any of them, and the residual ACF confirms it. So there is no remaining linear structure for a better SARIMA order to find.
>
> But normality fails badly. The Jarque–Bera p-value is below 0.001, skewness is 0.83, excess kurtosis is 4.67. That is not the model breaking; that is the 2018 flood and the 2024 drought sitting in the tail.
>
> It does matter for practice, though: the Gaussian intervals are probably too narrow, so read them as a lower bound on uncertainty. Sela will now show the forecast.

*Delivery: do not apologise for the normality failure. Frame it as an honest finding with a consequence.*

---


## 4. Sela, slides 14–17 (9:00 – 12:00)

### Slide 14. 2027 forecast (9:00)

> Thanks, Youpheng.
>
> We refit the frozen SARIMA on all 359 complete months, January 1997 to November 2026, and forecast 2027. December 2026 is incomplete on the forecast date, so the origin is November 2026.
>
> The peak is 35,353 in September. The trough is 740 in March. Compare those with the long-run averages for 1997 to 2025: September 32,892, March 1,112. So the model forecasts a near-normal 2027, close to the seasonal cycle, not a repeat of the 2018 flood or a repeat of the 2024 drought.
>
> In my view the point forecast is the least useful part. The September 95 percent interval runs from about 24,500 to 46,200. That range covers both a moderate and a strong flood season, and that range is the number a planner can actually use. Remember the residuals are fat-tailed, so read the band as a minimum width.

*Delivery: "near-normal" is the message. Repeat it once, do not add hedges.*

### Slide 15. How a planner should read it (9:50)

> So what do you do with it? Three users, three readings.
>
> For flood preparedness: plan for the upper half of the September band. The intervals are more likely too narrow than too wide, so 46,000 is the prudent ceiling.
>
> For dam and reservoir operators: the release window is June to October, and the forecast stays close to the long-run seasonal cycle. Nothing argues for an unusually wet or dry season. A normal operating rule is defensible.
>
> For irrigation and fisheries: March is the binding constraint. A trough near 740 cubic metres per second, with a 95 percent band from 0 to 11,600, is the planning figure.
>
> And note what we are not predicting. The model reproduces the shape of a normal year. It does not tell you the flood will arrive early, and it has no view on an extreme.

*Delivery: three users, three readings: keep the rhythm. The last sentence is the honesty line; say it slowly.*

### Slide 16. Four limitations (10:40)

> Now the limitations, bluntly.
>
> One: the data is modelled GloFAS, not the MRC gauge, and dry-season magnitudes are biased low. Observed gauge data is the validation step.
>
> Two: the holdout is only two years, and the test covers one year, eleven complete months. The 108-origin backtest reduces that dependence, but it does not remove it. 2026 also showed that the flood peak can come in above the seasonal pattern.
>
> Three: the models are univariate. No upstream rainfall, no dam release schedules, no ENSO, and those are exactly what a better forecast would need.
>
> Four: the residuals are fat-tailed, so the intervals are approximate. And there is a structural risk: dams being built on the upper Mekong are changing the flow regime, and a model fitted to past years cannot know about a dam that starts operating now.

*Delivery: number each one on your fingers. Do not read the cards.*

### Slide 17. Conclusion (11:30)

> To close.
>
> The seasonal cycle explains almost everything, and a parsimonious SARIMA captures it: 19 percent better than the seasonal-naive benchmark on validation, 15 percent over 108 origins, and still the best of the four models on the held-out 2026 test, 24 percent better than seasonal naive. Residuals pass the white-noise test, though not normality.
>
> The 2027 forecast is a near-normal year, with a September peak near 35,300 and a wide, honest uncertainty band.
>
> The next step is observed gauge data and upstream drivers.
>
> Thank you. We are happy to take questions.

*Delivery: stop talking after "questions". Do not fill the silence. Theara joins you at the front for Q&A.*

---


## Appendix slides (only if a marker asks)

These nine slides are backup. Do not present them in the twelve minutes.

### Slide 18. Reproducibility (backup)

> Everything is in the repository. The six project notebooks run in order: 01 exploration, 02 split, 03 baseline, 04 models, 05 validation and the 2026 test, 06 the 2027 forecast. They are executed end to end, and the README gives the commands to rebuild the data and re-run them. Every number on the slides comes from those notebooks and from `results/model_comparison.csv`. There is also a small Streamlit app in `app/` that reads the same files; slide 26 covers it.

### Slide 19. Model equations (backup)

> These are the two estimated models in full. The SARIMA has one autoregressive term, one seasonal difference, and seasonal moving-average terms at lags 12 and 24. The ETS is additive error, no trend, additive seasonality. Nothing was tuned by hand; both were estimated by maximum likelihood in statsmodels.

### Slide 20. Sensitivity checks (backup)

> We re-ran the comparisons that could have been arbitrary. Changing the ETS initialisation from estimated to heuristic gives 3,577 instead of 3,749, still behind SARIMA at 3,253. Picking any of the top three SARIMA orders changes AICc by less than two points and does not change the ranking. The conclusion survives all of them, and it also survives the held-out 2026 test: SARIMA stays the best of the four models.

### Slide 21. Held-out 2026 test (backup)

> This is the held-out 2026 test, scored once on the eleven complete months from January to November 2026. SARIMA stays the most accurate model: MAE 3,715, RMSE 5,085, and a bias of minus 523. Seasonal naive has MAE 4,891, so SARIMA is 24 percent better on this test. ETS has MAE 5,024, and random walk is far behind at 10,589. The figure shows SARIMA tracking the flood peak most closely, though it still under-forecasts the peak month. We did not retune anything on 2026.

### Slide 22. Baseline validation (backup)

> This is the baseline validation check for 2024 and 2025. The seasonal naive, the dashed grey line, repeats the same month from the previous year and follows the monsoon shape. The random walk, the flat grey line, holds the last value and misses the cycle completely. Seasonal naive has MAE 2,911; random walk has MAE 11,237, which is 74 percent worse. That is why seasonal naive, not random walk, is the benchmark the real models must beat.

### Slide 23. Annual means and extremes (backup)

> This is the annual view of the training period. Annual means range from 9,525 in 1998 to 15,380 in 2018, but there is no persistent upward or downward direction. Annual peaks range from about 26,000 to 50,762, the August 2018 flood, and annual troughs stay low, with the March 2020 low at 372. The year-to-year variation is real, which is why a trend term would fit noise rather than signal.

### Slide 24. STL decomposition (backup)

> The STL decomposition confirms what the plots suggested. The seasonal component reproduces the annual flood pulse almost exactly every year, with seasonal strength 0.880. The trend component moves slowly, between low and high multi-year states, but its strength is only 0.055, so it is low-frequency variability rather than a persistent drift. The residuals spike in flood and drought years, which the seasonal model does not explain. This is the basis for modelling the season without a trend term.

### Slide 25. ACF/PACF (backup)

> The level ACF decays slowly and has clear spikes at lags 12 and 24, which is the seasonal cycle. After one seasonal difference, the ACF is close to white noise and the cycle is gone. The lag-1 autocorrelation of the differenced series is 0.411, which implies one autoregressive term. Those diagnostics imply d equals zero, D equals one, one AR term and seasonal moving-average terms: the starting point for the six SARIMA candidates, with the final choice made by AICc and parsimony.

### Slide 26. Web app and tool stack (backup)

> If a marker asks whether there is an interactive view: yes, a small Streamlit app lives in `app/`. It reads the same committed data, results and figures and never writes to them. Six pages: Home, Data Explorer, EDA, Forecast, Model and About. The Forecast page refits the frozen SARIMA(1,0,0)(0,1,2)₁₂ live; with origin 2026-11 and horizon 13 it reproduces `results/forecasts.csv` exactly. The Model page shows the fitted estimates, AIC and BIC. You run it with `streamlit run app/app.py` from the repository root. Deployment is optional and ungraded, so the notebooks and committed results remain our main evidence.

---


## Q&A preparation

Answer in one or two sentences, then stop. Whoever owns the section answers; the others only add if the question is aimed at them.

| Question | Short answer | Who |
|---|---|---|
| Why not use the observed MRC gauge? | It needs a paid request that was still pending. GloFAS is the registered source, and we flag the dry-season bias explicitly. | Theara |
| Why this grid cell? | It is the highest-water 0.05° cell that actually carries main-stem flow: about 22 % visible water and mean discharge ≈12,230 m³/s. Cells east of the town centre return near-zero modelled discharge. | Theara |
| GloFAS goes back to 1979, so why start in 1997? | The Open-Meteo Flood API returns nulls before 1997, so the usable record starts in 1997. The same API continues to update the GloFAS series as new days arrive. | Theara |
| Why does the data stop in November 2026? | December 2026 is incomplete on the forecast date (21 December 2026: 21 of 31 days). A month enters only when its daily record is complete. Re-running notebook 06 after 1 January moves the origin to December 2026. | Theara |
| Why these SARIMA orders? | ACF/PACF imply one seasonal difference and one AR term; the six-candidate AICc comparison picks the seasonal MA structure, and we chose on parsimony. | Udomvirak |
| Why no trend term? | STL trend strength is 0.055 and ADF/KPSS show no unit root. A trend would fit noise. | Udomvirak |
| Is a 15 percent improvement meaningful? | MASE falls from about 1.2 for seasonal naive to 1.04 for SARIMA, and the gain holds flat across all twelve horizons, not just at h = 1. | Youpheng |
| How did the model do on the 2026 test? | SARIMA stayed the most accurate of the four: MAE 3,715 against 4,891 for seasonal naive. Test MASE rose to 1.15 because the 2026 flood peak was very high; we report it and did not retune. | Youpheng |
| Why is the interval so wide? | Seasonal amplitude plus fat-tailed residuals, with a residual standard deviation of about 3,900. The width is real uncertainty, not a plotting error. | Youpheng |
| Can it predict a flood year like 2018? | No. It forecasts the seasonal shape, not extremes. An exceedance or GEV model on top would be the right tool. In 2026 the 95% September interval did cover the observed peak. | Sela |
| Why not Prophet or an LSTM? | 359 monthly observations is small, and classical models are interpretable and reproducible. A benchmark-first comparison is the stronger result at this sample size. | Udomvirak |
| What about climate change and dams? | That is the main structural risk. Rolling refits help, but the real fix is covariates for upstream storage and rainfall. | Sela |
| What is the next step? | Observed MRC discharge for validation, then upstream rainfall and reservoir data as exogenous inputs. | Theara |
| Is there a web app or dashboard? | Yes, an optional Streamlit app in `app/`: six pages reading the committed files, with a live SARIMA refit. Run `streamlit run app/app.py`. Deployment is optional and ungraded (slide 26). | Udomvirak |

**If a question is about code or a number you do not remember:** say "That is in the project notebooks, we can show you the cell after the talk." Do not guess.

---


## Numbers cheat sheet

| Item | Value |
|---|---|
| Training sample | 324 months, 1997-01 to 2023-12 |
| Validation sample | 24 months, 2024-01 to 2025-12 |
| Held-out test | 2026-01 to 2026-11 (11 complete months; 2026-12 incomplete on 2026-12-21) |
| Final fit sample | 359 complete months, 1997-01 to 2026-11 (origin 2026-11) |
| Training mean / min / max | 12,121 / 372 (Mar 2020) / 50,762 (Aug 2018) |
| Training September mean | 32,532 (22.4% of annual flow) |
| Training March mean | 1,149 (0.8%) |
| STL seasonal / trend strength (training) | 0.880 / 0.055 |
| SARIMA order | (1,0,0)(0,1,2)₁₂, no trend, training AICc 6064.8 |
| SARIMA coefficients (training fit) | AR1 0.496; SMA12 −0.779; SMA24 −0.127 |
| ETS | (A,N,A), α = 0.182, γ = 0, training AICc 5402.9 |
| Holdout MAE | SARIMA 2,352 · ETS 2,756 · naive 2,911 · RW 11,237 |
| Holdout RMSE | 3,506 · 3,904 · 4,341 · 15,986 |
| Holdout MASE | 0.72 · 0.84 · 0.89 · 3.42 |
| Backtest MAE (108 origins) | SARIMA 3,253 · ETS 3,749 · naive 3,813 · RW 12,946 |
| Backtest RMSE | 5,274 · 5,541 · 6,401 · 17,303 |
| Backtest MASE | 1.04 · 1.20 · 1.22 · 4.11 |
| Backtest errors | 108 origins × 12 months = 5,184 |
| ETS heuristic-init backtest MAE | 3,577 |
| Test 2026 MAE (11 months) | SARIMA 3,715 · ETS 5,024 · naive 4,891 · RW 10,589 |
| Test 2026 RMSE | 5,085 · 5,452 · 6,737 · 16,415 |
| Test 2026 MASE | 1.15 · 1.56 · 1.52 · 3.28 |
| Test 2026 SARIMA bias | −523 m³/s (actual − forecast) |
| 2026 August / September actual | 39,395 / 41,115 m³/s |
| 2026 September SARIMA forecast | 33,532 (95% CI 24,906–42,159; observed 41,115 inside) |
| Ljung–Box p (training residuals) | 0.883 (12) · 0.227 (24) · 0.430 (36) |
| Jarque–Bera p | 3.23e-70 (< 0.001); skew 0.83; excess kurtosis 4.67 |
| 2027 peak | 35,353 in September (95% CI 24,520–46,186) |
| 2027 trough | 740 in March (95% CI 0–11,559) |
| 2027 August | 31,661 (95% CI 20,828–42,494) |
| Historical means 1997–2025 | September 32,892; March 1,112 |
| Forecast file | `results/forecasts.csv` (12 rows, 2027-01 to 2027-12) |

---


## Rehearsal checklist

- [ ] Run the deck once with a timer, all four speakers, no stopping.
- [ ] Each speaker says their first and last sentence from memory.
- [ ] Clicker tested; know who advances which slide.
- [ ] Swap-in plan: if someone is absent, the next speaker reads their notes; every section is written to be readable aloud.
- [ ] Deck copied to a USB stick and into the group chat (`TSA301-M1-G5-MekongFlow_Slides.pptx`).
- [ ] Repository link ready to show if asked: `github.com/ThearaGithub/TSA301-M1-G5-MekongFlow`.
- [ ] Before 2 January 2027, 23:59: if `python src/fetch_glofas_openmeteo.py` is re-run after 1 January 2027, re-run notebook 06, check whether the 2027 numbers changed, and re-export `docs/presentation.pdf` if they did.
- [ ] Every member can open notebooks 01–06 and point to their own contribution evidence in `docs/team_contributions.md`.
- [ ] App demo ready if asked: `streamlit run app/app.py` opens the six-page viewer; slide 26 covers it.
