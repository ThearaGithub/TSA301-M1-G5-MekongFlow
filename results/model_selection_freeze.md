# Frozen model selection and evaluation protocol

Recorded 2026-12-20. The selected model and the test protocol below were fixed before the held-out 2026 outcomes were opened. The selection itself dates from 2026-12-12 (commit `94aea00`), which already contains the SARIMA(1,0,0)(0,1,2)₁₂ selection, its 2024–2025 holdout metrics and its 2026 forecast. The 2026 actual values were added to the Open-Meteo GloFAS series on 2026-12-20, after that commit.

## Frozen decision

| Item | Frozen choice |
|---|---|
| Selected model | SARIMA(1,0,0)(0,1,2)₁₂, `trend="n"`, MLE fit with default stationarity and invertibility constraints |
| Why | Lowest validation MAE/RMSE (2,352 / 3,506 m³/s) and lowest rolling-origin MAE/RMSE/MASE among the candidates; residual Ljung-Box does not reject white noise at lags 12, 24, 36 |
| Comparators | ETS(A,N,A) (`trend=None`, additive seasonality of period 12, estimated initialization); seasonal naïve (lag 12); random walk (secondary reference) |
| Preprocessing | None. No missing months, no duplicates, no interpolation, no transformation; all values kept, including flood extremes |
| Seasonal period | 12 months, fixed from the training-period EDA (not re-estimated on validation or test) |
| Validation protocol | One 24-month holdout (2024-01 to 2025-12) from a model fitted on 1997-01 to 2023-12; plus a rolling-origin backtest with 108 monthly origins (2016-01 to 2024-12), horizon 12 months, refit at every origin, orders held fixed |
| Held-out test protocol | Refit the selected model and each comparator on 1997-01 to 2025-12 only; forecast 2026-01 to 2026-12 (12 monthly steps) at origin 2025-12; evaluate against complete months of 2026 only |
| Complete months rule | A month enters the test score only when the raw daily record covers every calendar day of that month. On 2026-12-20 (and on the 2026-12-21 refresh) the complete test months are 2026-01 to 2026-11; December 2026 is excluded as incomplete |
| Metrics | MAE, RMSE and bias in m³/s; MASE scaled by the mean absolute 12-month difference of the estimation sample (lower is better; below 1 beats the seasonal-naïve scale) |
| No tuning rule | No order, transformation or setting changes after seeing the test values. If test accuracy is poor, it is reported as a limitation, not fixed by retuning on test |

## What would change this decision

Only new information from 2027 onward, or a documented reviewer request that is recorded as a new dated protocol. A poor test score is reported honestly and does not reopen the selection.
