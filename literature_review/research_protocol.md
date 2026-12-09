# Research protocol — draft v0.1

Question: does characterization-first, market-specific model-family selection reduce out-of-sample forecast loss relative to a common model-family selection rule?

## Forecast target

The one-session-ahead logarithmic return is

$$
r_{t+1}=\ln\left(\frac{P_{t+1}}{P_t}\right)
=\ln(P_{t+1})-\ln(P_t).
$$

Given a predicted log return $\widehat{r}_{t+1}$, the transformed price point forecast is

$$
\widehat{P}_{t+1}=P_t\exp(\widehat{r}_{t+1}).
$$

This is not necessarily the conditional mean price.

## Experimental design

- Assets: BTC/USD, XAU/USD; daily observations; each retains its own trading calendar.
- Proposed dates: 2020-01-01 through 2026-11-30 inclusive; actual coverage must be verified.
- Training: 2020–2024; validation: 2025; final test: January–November 2026. Assign observations by target date. Earlier 2025 pilots are exploratory, not independent evidence.
- Primary loss: MAE of log returns, reported per asset. Also RMSE, MASE (document training-only scale), directional accuracy, residual diagnostics and price errors.
- Baselines: zero predicted return (naïve price forecast), historical mean return, momentum. Compare common model family (separate parameters) versus independently selected families. Use validation MASE averaged across assets for common selection, and within-asset validation MASE for local selection. Freeze rules before final testing.
- Candidates: deterministic trend regression, AR/MA/ARMA/ARIMA, one nonlinear autoregression. R for classical TSA; Python for nonlinear methods. Optional external predictors only if release timestamps and historical availability are verifiable.
- Statistical checks: ADF, KPSS, ACF/PACF, residual Ljung–Box, characteristic roots; paired loss uncertainty with time-dependence-aware methods where feasible. Keep null and negative results.
- No random shuffle. Transformations, estimation, features and selection must use only information available at each origin. Holdout cannot guide tuning. Log changes to protocol before opening final results.
- Secondary trading experiment: $1,000 per strategy, long/cash, next-session open execution, no leverage, explicit transaction costs and sensitivity analysis; compare buy and hold and cash. Forecast close-to-close accuracy is not identical to executable trading performance. Define executable holding interval and terminal liquidation before simulation.

Pending: group/lecturer approval, data and licensing verification, exact candidate grids and execution cost assumptions. No new forecasts or backtests have been run.
