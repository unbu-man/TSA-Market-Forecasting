# Task 1 — Literature evidence notes

## Research gap

Our research asks whether market-specific model-family selection improves held-out daily return forecasts for BTC/USD and XAU/USD. A common selection rule with asset-specific coefficients is NOT a fully pooled global model. We do not claim that a common model must perform worse or that predicting prices implies profitable trading.

## Article 1 — Gradojevic et al. (2023)

Reference: Gradojevic, N., Kukolj, D., Adcock, R., & Djakovic, V. Forecasting Bitcoin with technical analysis: A not-so-random forest? International Journal of Forecasting, 39(1), 1–17. https://doi.org/10.1016/j.ijforecast.2021.08.001

- Question: whether historical technical variables can forecast BTC/USD returns at hourly and daily frequencies.
- Data: hourly and daily Bitcoin exchange-rate returns and technical indicators; exact sample endpoints and data provider require full-text confirmation.
- Methods: deep artificial neural networks and random forests, with random walk and ARMAX benchmarks.
- Reported findings: nonlinear models improved daily forecasts relative to benchmarks in the authors' tests; hourly predictability was generally limited, with dependence on volatility regimes.
- Limitation for our project: these historical results do not establish predictability during 2020–2026, gold predictability, or after-cost trading profitability.
- Adaptation: compare a random-forest autoregression against classical models, using strictly past-only features and chronological validation. A full replication of the paper is outside the initial scope.
- Source verified: publisher record https://www.sciencedirect.com/science/article/pii/S0169207021001230 and bibliographic record https://ideas.repec.org/a/eee/intfor/v39y2023i1p1-17.html.

## Article 2 — Aye et al. (2015)

Reference: Aye, G., Gupta, R., Hammoudeh, S., & Kim, W. J. Forecasting the price of gold using dynamic model averaging. International Review of Financial Analysis, 41, 257–266. https://doi.org/10.1016/j.irfa.2015.03.010

- Question: whether accommodating model and parameter uncertainty helps forecast gold returns.
- Data: monthly predictor data; initial estimation February 1992–September 1999, recursive out-of-sample October 1999–November 2013.
- Methods: dynamic model averaging (DMA) and dynamic model selection (DMS); candidate models receive time-varying weights.
- Reported findings: DMS performed best overall across the forecast horizons considered.
- Limitation: monthly results cannot be directly applied to daily XAU/USD returns; macroeconomic availability and revision timing matter.
- Adaptation: test market-specific predictors as an optional ablation. Our primary comparison uses a fixed, validated family-selection rule, not a claimed replication of DMA/DMS.
- Source verified: https://www.sciencedirect.com/science/article/pii/S1057521915000472 and https://ideas.repec.org/a/eee/finana/v41y2015icp257-266.html.

## Article 3 — Montero-Manso & Hyndman (2021)

Reference: Montero-Manso, P., & Hyndman, R. J. Principles and algorithms for forecasting groups of time series: Locality and globality. International Journal of Forecasting, 37(4), 1632–1653. https://doi.org/10.1016/j.ijforecast.2021.03.004

- Question: how forecasting separately fitted local models compares with methods trained across a collection of series.
- Methods: theoretical comparison of local/global function classes and generalization, plus empirical investigations.
- Reported contribution: global forecasting need not assume similar series and can provide a useful complexity/generalization tradeoff.
- Limitation: a two-asset study is much smaller than many multi-series forecasting settings.
- Adaptation: compare common-family selection versus individual-family selection with identical candidate grids; treat pooled cross-learning as a separate optional experiment.
- Source verified: https://research.monash.edu/en/publications/principles-and-algorithms-for-forecasting-groups-of-time-series-l/ and https://arxiv.org/abs/2008.00444.

## Verification checklist

The bibliographic details and qualitative findings above were checked against available publisher/index summaries. Full-text extraction is not complete. Before lecturer submission, retrieve the full articles, record exact equations, model settings, metrics, numerical findings with table/page references and methodological limitations. Do not invent unavailable values.

## Primary experiment specification

The forecast target is

$$
r_{t+1}=\ln\left(\frac{P_{t+1}}{P_t}\right).
$$

The zero-return benchmark is $\widehat{r}_{t+1}=0$.
 Assign splits by target observation date. Establish candidate families on training data, use 2025 validation to select common versus local families, and reserve 2026 for final evaluation. Compare MAE per market; choose models by training-scaled validation MASE so scores are comparable across markets. Report all benchmarks and negative results.
