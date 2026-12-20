# Results
Store final plots, forecasts and model comparison tables here. Label units, timestamps, forecast horizon and evaluation period. Do not store sensitive data. Update the README with interpretation, not just screenshots.

## Files to create using your own data
- `model_comparison.csv`: one row per model, with evaluation period/protocol, horizon, validation MAE/RMSE and final test metrics when available under the frozen evaluation procedure. Use the same evaluation conditions for model comparisons.
- `forecasts.csv`: future timestamp, forecast value, target units, and prediction interval bounds if appropriate. These are future forecasts, not validation predictions.
- `figures/`: labelled time plots, actual-versus-forecast plots, model comparison and final forecast visualizations.

Do not fill final results with the fictional practice example. Do not tune the model using the held-out test results.
