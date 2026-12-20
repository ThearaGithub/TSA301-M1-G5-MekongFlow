# TSA301 M1 · Group G05 · Speaker script

**Project:** Forecasting monthly Mekong discharge at Kratie with SARIMA and exponential smoothing
**Deck:** `TSA301-M1-G5-MekongFlow_Slides.pptx`, 16 main slides + 3 appendix slides
**Total time:** 12 minutes presenting + Q&A
**Format:** 4 speakers, 3 minutes each, in this order

| # | Speaker | Slides | Clock |
|---|---|---|---|
| 1 | **Theara** (Khon Sotheara) | 1–6 | 0:00 – 3:00 |
| 2 | **Udomvirak** (Khann Udomvirak) | 7–9 | 3:00 – 6:00 |
| 3 | **Youpheng** (Cheang Youpheng) | 10–12 | 6:00 – 9:00 |
| 4 | **Sela** (Chea Sela) | 13–16 | 9:00 – 12:00 |

---


## How to use this script

1. The full script is also in the **speaker notes** of every slide. Open PowerPoint → **View → Notes Page**, or use Presenter View.
2. The script is written to be **spoken**, not read word for word. Learn the first and last sentence of your section, then talk to the slide.
3. Each section is about **390 spoken words ≈ 3 minutes** at a calm pace (130 words per minute). If you speak faster, slow down; do not add content.
4. The clock is cumulative. If a speaker runs over, the next speaker absorbs it by dropping the bracketed `[optional]` sentences.
5. Never read a number that is not on the slide. Where the script rounds a figure on purpose (12,000 for 12,168; "15 to 19 percent"; "about 24,900 to 42,100"), the exact value is on the slide or in the appendix; keep the rounded form and do not read decimals aloud.

### If you are running late
- Theara: drop the third bullet on slide 5 (peak-height point).
- Udomvirak: drop the last sentence of slide 8 (the lag-24 explanation).
- Youpheng: drop the heuristic-initialisation sentence on slide 11.
- Sela: drop the fourth limitation on slide 15.

### If you are running early
- Add the numbers cheat sheet detail from the appendix, or take one question before moving on.

---


## 1. Theara, slides 1–6 (0:00 – 3:00)

### Slide 1. Title (0:00)

> Good morning everyone. We are Group 5: Khann Udomvirak, Cheang Youpheng, Chea Sela, and I am Khon Sotheara.
>
> Our project forecasts monthly Mekong River discharge at Kratie, Cambodia, twelve months ahead. We compare SARIMA and exponential smoothing against two naive benchmarks, because a forecast only earns its place if it beats "same month last year".

*Delivery: stand still, no clicking yet. This is the only slide where you talk before advancing.*

### Slide 2. Roadmap (0:00:25)

> Here is the plan: I set up the problem and the data, Udomvirak takes the method, Youpheng the results, and Sela the forecast.

*Delivery: five seconds, then move. Do not read the table aloud.*

### Slide 3. One gauge that summarises the upper Mekong (0:00:40)

> Why Kratie? It is the reference gauge on the main stem upstream of Phnom Penh, before the river splits into the Tonle Sap and the delta. Almost all the water that arrives in Cambodia passes this one gauge, so a single series summarises the whole upper catchment.
>
> Three decisions depend on it. Flood-season preparedness. Dam and reservoir release scheduling. Irrigation and fisheries planning around the Tonle Sap flood pulse.
>
> And look at the scale. August 2018: 50,755 cubic metres per second. April 2024: 302. A factor of 168 in the same river.

*Delivery: point at the 50,755 and the 302 tiles. Pause after "factor of 168".*

### Slide 4. GloFAS data (0:01:15)

> Our data is GloFAS version 4, the Copernicus global flood awareness reanalysis. It is modelled discharge on a five-kilometre grid, daily, from 1979. We take the grid cell on the main channel and average daily values to monthly means.
>
> We use 348 complete months, January 1997 to December 2025, with no gaps, no duplicates, and every monthly value is exactly the mean of its daily values.
>
> One honesty point. GloFAS is modelled, not gauged. Dry-season levels run lower than the real MRC gauge at Kratie, so we trust the seasonal shape and the year-to-year ordering, not the absolute dry-season numbers. That caveat is written into the notebook.

*Delivery: the "honesty point" box is the most important part of your section. Slow down for it.*

### Slide 5. A stable twelve-month cycle, no trend (0:02:00)

> Here is the series. Mean flow is about 12,000 cubic metres per second; the range is enormous.
>
> Three things stand out. The twelve-month cycle dominates completely. There is no persistent trend across twenty-nine years. And the year-to-year variation sits in the height of the flood peak, not in the timing; the river peaks every August or September, without fail.

*Delivery: trace one monsoon cycle with your hand. Do not read the axis.*

### Slide 6. Seasonality is the whole story (0:02:30)

> The seasonality is the story. September averages 32,877 cubic metres per second and carries 22.5 percent of the annual flow. March averages 1,116 and carries less than one percent.
>
> STL puts seasonal strength at 0.905 (very strong) and trend strength at 0.088. That single fact drives the whole method: the model has to capture the season, and it does not need to chase a trend.
>
> Udomvirak will show how that becomes a model.

*Delivery: hand over with eye contact to Udomvirak, then sit down. Do not linger on the slide.*

---


## 2. Udomvirak, slides 7–9 (3:00 – 6:00)

### Slide 7. Stationarity and the orders it implies (3:00)

> Thank you, Theara.
>
> First question: is the series stationary? The ADF and KPSS tests agree at every level. The level series is stationary in the mean, and so is the seasonally differenced series. Both tests, both directions, same answer.
>
> We still take one seasonal difference. That is deliberate: the seasonal pattern is so strong that a model without it would be badly biased.
>
> Look at the right. The ACF decays slowly with spikes at lag 12 and 24. After seasonal differencing the lag-12 spike is gone, and the lag-1 autocorrelation is 0.399. That gives us the structure at the bottom: no regular differencing, one seasonal difference, one autoregressive term, and seasonal moving-average terms.

*Delivery: the bottom bar is your summary. Say it while pointing at it.*

### Slide 8. SARIMA selection (3:50)

> We fitted six candidate SARIMAs and ranked them by AICc. The winner is SARIMA(1,0,0)(0,1,2) with twelve-month seasonality, and no trend term.
>
> Now, an honest point about the table. The top three differ by 1.6 AICc points. That is not real evidence; it is noise. So we chose on parsimony, not on the third decimal. Anyone can reproduce the ranking from the notebook.
>
> The coefficients on the right are all significant. The AR term is 0.496. The seasonal MA term at lag 12 is minus 0.779, which absorbs the monsoon. There is also a smaller term at lag 24, because seasonal differencing leaves a two-year echo. And no trend: trend strength was 0.088, so a trend term would be fitting noise.

*Delivery: this slide is the one a marker will probe. Know that AICc differences under about 2 are not meaningful.*

### Slide 9. ETS, benchmarks, protocol (4:35)

> For exponential smoothing we compared four variants and chose ETS(A,N,A): additive error, no trend, additive seasonality. Alpha is 0.18, so it updates slowly, and gamma is essentially zero, so the seasonal pattern is treated as fixed.
>
> One warning, in the amber box. AICc is not comparable across SARIMA and ETS, because the two likelihoods are defined differently. So we never rank across families with AICc. We rank on forecast error, which is the next section.
>
> The protocol is on the right. Train on 1997 to 2023 and hold out 2024 and 2025: twenty-four months the models never see. Then a rolling-origin backtest: 108 monthly origins from January 2016 to December 2024, twelve months ahead from each, refitting both models every time. That is 5,184 forecast errors. Metrics are MAE, RMSE and MASE, with MASE scaled by the in-sample seasonal-naive error. And we always compare against two benchmarks: seasonal naive and a random walk.
>
> Youpheng has the results.

*Delivery: "refitting at every origin" is the detail that earns credibility. Say it clearly.*

---


## 3. Youpheng, slides 10–12 (6:00 – 9:00)

### Slide 10. Holdout (6:00)

> Thank you.
>
> Start with the holdout: 2024 and 2025, years the models never saw. SARIMA has the lowest MAE at 2,352 cubic metres per second. ETS is next at 2,762. Seasonal naive is 2,910. And a random walk is hopeless at 11,234, which is a useful reminder of why we need a model at all.
>
> SARIMA is 19 percent better than seasonal naive. The plot shows why: 2024 was a low-flow year, 2025 recovered, and SARIMA tracks the shape of both.
>
> Two things I will not oversell. First, both real models under-forecast on average, with a bias of plus 1,236 for SARIMA. Second, the shaded interval is wide. That is not a defect in the plot; it is the actual uncertainty.

*Delivery: "which is a useful reminder of why we need a model at all" is the line that lands. Pause after it.*

### Slide 11. 108-origin backtest (6:50)

> One holdout is one draw, so we backtested. 108 origins, twelve months ahead from each, refitting at every origin.
>
> The ranking is the same and the gaps are wider. SARIMA 3,248. ETS 3,761. Seasonal naive 3,811. Random walk 12,939. SARIMA beats seasonal naive by about 15 percent, now averaged over 5,184 errors rather than 24.
>
> The right-hand panel is the interesting part. SARIMA is flat across all twelve horizons. ETS degrades as the horizon grows and is actually worse than seasonal naive by month four. So the choice is not close, and it is not an artefact of one year.
>
> We also stress-tested a choice that looked arbitrary. If we initialise ETS heuristically instead of estimating the states, its MAE improves to 3,575, better, but still behind SARIMA. The ranking survives.

*Delivery: the flat-versus-degrading lines are the visual argument. Point at them.*

### Slide 12. Residual diagnostics (7:50)

> Finally, the residuals. If the model has captured the structure, what is left should be white noise.
>
> Ljung–Box gives p equal to 0.884 at lag 12, 0.227 at 24, and 0.430 at 36. We cannot reject white noise at any of them, and the residual ACF confirms it. So there is no remaining linear structure for a better SARIMA order to find.
>
> But normality fails badly. The Jarque–Bera p-value is below 0.001, skewness is 0.83, excess kurtosis is 4.67. That is not the model breaking; that is the 2018 flood and the 2024 drought sitting in the tail.
>
> It does matter for practice, though: the Gaussian intervals are probably too narrow, so read them as a lower bound on uncertainty. Sela will now show the forecast.

*Delivery: do not apologise for the normality failure. Frame it as an honest finding with a consequence.*

---


## 4. Sela, slides 13–16 (9:00 – 12:00)

### Slide 13. 2026 forecast (9:00)

> Thanks, Youpheng.
>
> We refit SARIMA on all 348 months and forecast 2026. The peak is 33,517 in September. The trough is 1,050 in March.
>
> Compare those with the historical averages: September 32,877, March 1,116. So the model forecasts a near-normal year, not a repeat of the 2018 flood, not a repeat of the 2024 drought.
>
> In my view the point forecast is the least useful part. The September 95 percent interval runs from about 24,900 to 42,100. That range covers both a moderate and a strong flood season, and that range is the number a planner can actually use.

*Delivery: "near-normal" is the message. Repeat it once, do not add hedges.*

### Slide 14. How a planner should read it (9:50)

> So what do you do with it? Three users, three readings.
>
> For flood preparedness: plan for the upper half of the September band. The intervals are more likely too narrow than too wide, so 42,000 is the prudent ceiling.
>
> For dam and reservoir operators: the release window is June to October, and nothing in the forecast argues for an unusually wet or dry season. A normal operating rule is defensible.
>
> For irrigation and fisheries: March is the binding constraint. A trough near 1,000 cubic metres per second is business as usual; this forecast offers no relief.
>
> And note what we are not predicting. The model reproduces the shape of a normal year. It does not tell you the flood will arrive early, and it has no view on an extreme.

*Delivery: three users, three readings: keep the rhythm. The last sentence is the honesty line; say it slowly.*

### Slide 15. Four limitations (10:40)

> Now the limitations, bluntly.
>
> One: the data is modelled GloFAS, not the MRC gauge, and dry-season magnitudes are biased low. Observed gauge data is the validation step.
>
> Two: the holdout is only two years. The 108-origin backtest reduces that dependence, but it does not remove it.
>
> Three: the models are univariate. No upstream rainfall, no dam release schedules, no ENSO, and those are exactly what a better forecast would need.
>
> Four: the residuals are fat-tailed, so the intervals are approximate. And there is a structural risk: dams being built on the upper Mekong are changing the flow regime, and a model fitted to 1997 to 2023 cannot know about a dam that starts operating in 2026.

*Delivery: number each one on your fingers. Do not read the cards.*

### Slide 16. Conclusion (11:30)

> To close.
>
> The seasonal cycle explains almost everything, and a parsimonious SARIMA captures it: 15 to 19 percent better than the seasonal-naive benchmark, stable across 108 origins, with residuals that pass the white-noise test.
>
> The 2026 forecast is a near-normal year, with a September peak centred near 33,500 and a wide, honest uncertainty band.
>
> The next step is observed gauge data and upstream drivers.
>
> Thank you. We are happy to take questions.

*Delivery: stop talking after "questions". Do not fill the silence. Theara joins you at the front for Q&A.*

---

## Appendix slides (only if a marker asks)

These three slides are backup. Do not present them in the twelve minutes.

### Slide 17. Reproducibility (backup)

> Everything is in the repository. CP1 is the exploratory notebook, CP2 fits the models, runs the backtest and produces the forecast. Both are executed end to end and the README gives the exact commands to rebuild the data and re-run them. Every number on the slides comes from those two notebooks.

### Slide 18. Model equations (backup)

> These are the two estimated models in full. The SARIMA has one autoregressive term, one seasonal difference, and seasonal moving-average terms at lags 12 and 24. The ETS is additive error, no trend, additive seasonality. Nothing was tuned by hand; both were estimated by maximum likelihood in statsmodels.

### Slide 19. Sensitivity checks (backup)

> We re-ran the comparisons that could have been arbitrary. Changing the ETS initialisation from estimated to heuristic gives 3,575 instead of 3,761, still behind SARIMA. Picking any of the top three SARIMA orders changes AICc by less than two points and does not change the ranking. The conclusion survives all of them.

---

## Q&A preparation

Answer in one or two sentences, then stop. Whoever owns the section answers; the others only add if the question is aimed at them.

| Question | Short answer | Who |
|---|---|---|
| Why not use the observed MRC gauge? | It needs a paid request that was still pending. GloFAS is the registered source, and we flag the dry-season bias explicitly. | Theara |
| GloFAS goes back to 1979, so why start in 1997? | The interim API returns nulls before 1997. The official Copernicus extraction will extend the record; the notebooks re-run unchanged. | Theara |
| Why these SARIMA orders? | ACF/PACF imply one seasonal difference and one AR term; the six-candidate AICc comparison picks the seasonal MA structure, and we chose the most parsimonious. | Udomvirak |
| Why no trend term? | STL trend strength is 0.088 and ADF/KPSS show no unit root. A trend would fit noise. | Udomvirak |
| Is a 15 percent improvement meaningful? | MASE falls from about 1.2 for seasonal naive to 1.0 for SARIMA, and the gain holds flat across all twelve horizons, not just at h = 1. | Youpheng |
| Why is the interval so wide? | Seasonal amplitude plus fat-tailed residuals, with a residual standard deviation of about 3,900. The width is real uncertainty, not a plotting error. | Youpheng |
| Can it predict a flood year like 2018? | No. It forecasts the seasonal shape, not extremes. An exceedance or GEV model on top would be the right tool. | Sela |
| Why not Prophet or an LSTM? | 348 monthly observations is small, and classical models are interpretable and reproducible. A benchmark-first comparison is the stronger result at this sample size. | Udomvirak |
| What about climate change and dams? | That is the main structural risk. Rolling refits help, but the real fix is covariates for upstream storage and rainfall. | Sela |
| What is the next step? | Observed MRC discharge for validation, then upstream rainfall and reservoir data as exogenous inputs. | Theara |

**If a question is about code or a number you do not remember:** say "That is in the CP2 notebook, we can show you the cell after the talk." Do not guess.

---


## Numbers cheat sheet

| Item | Value |
|---|---|
| Series | 348 months, 1997-01 to 2025-12, monthly mean m³/s |
| Mean / min / max | 12,168 / 302 / 50,755 |
| September mean | 32,877 (22.5% of annual flow) |
| March mean | 1,116 (0.8%) |
| STL seasonal / trend strength | 0.905 / 0.088 |
| SARIMA order | (1,0,0)(0,1,2)₁₂, no trend, AICc 6064.6 |
| SARIMA coefficients | AR1 0.496; SMA12 −0.779; SMA24 −0.127 |
| ETS | (A,N,A), α = 0.182, γ = 0, AICc 5402.9 |
| Holdout MAE | SARIMA 2,352 · ETS 2,762 · naive 2,910 · RW 11,234 |
| Holdout MASE | 0.72 · 0.84 · 0.89 · 3.42 |
| Backtest MAE | SARIMA 3,248 · ETS 3,761 · naive 3,811 · RW 12,939 |
| Backtest errors | 108 origins × 12 months = 5,184 |
| Ljung–Box p | 0.884 (12) · 0.227 (24) · 0.430 (36) |
| Jarque–Bera p | < 0.001; skew 0.83; excess kurtosis 4.67 |
| 2026 peak | 33,517 in September (95% CI 24,894–42,140) |
| 2026 trough | 1,050 in March |

---


## Rehearsal checklist

- [ ] Run the deck once with a timer, all four speakers, no stopping.
- [ ] Each speaker says their first and last sentence from memory.
- [ ] Clicker tested; know who advances which slide.
- [ ] Swap-in plan: if someone is absent, the next speaker reads their notes; every section is written to be readable aloud.
- [ ] Deck copied to a USB stick and into the group chat (`TSA301-M1-G5-MekongFlow_Slides.pptx`).
- [ ] Repository link ready to show if asked: `github.com/ThearaGithub/TSA301-M1-G5-MekongFlow`.
