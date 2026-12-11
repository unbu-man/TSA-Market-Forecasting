# Research roadmap

Updated December 11, 2026.

| Task | Deliverable | Status |
| --- | --- | --- |
| 1 | Research protocol, literature review, and lecturer approval | **Ready for review.** The protocol, literature review, and approval outline are drafted. Group and lecturer approval are pending. [Research protocol](literature_review/research_protocol.md) |
| 2 | Daily BTC/USD and XAU/USD data with provenance | **Acquired and verified.** Both Dukascopy datasets were archived locally with source and file checksums. Permission to share them is pending. [Data sources](data/README.md) |
| 3 | Data quality, cleaning, transformations, and splits | **Complete.** Verified both trading calendars, calculated log returns, and prepared the chronological training, validation, and holdout splits. [Data preparation code](src/Python/prepare_data.py) |
| 4 | Exploratory analysis for each market | **Complete.** Generated and interpreted training-period diagnostic and rolling-volatility plots for both markets. [Analysis code](src/R/characterize.R) |
| 5 | Stationarity, autocovariance, trends, and roots | **Complete.** Ran stationarity tests, examined autocovariance and autocorrelation, fitted trends, and checked characteristic roots. [Derivations](mathematical_theory/derivations.md) |
| 6 | AR, MA, ARMA, and ARIMA | **Complete.** Fitted and scored the classical models using rolling forecast origins. [R forecasting code](src/R/forecast.R) |
| 7 | Incremental predictive information | **Complete.** Measured training-period mutual information and compared random forests with lagged returns alone and with added OHLC features. The added features showed no clear holdout gain. [Nonlinear forecasting code](src/Python/nonlinear.py) |
| 8 | Nonlinear forecasting and market-specific model selection | **Complete.** Ran both random forest candidates. The 2025 validation selected zero return for BTC/USD and the historical mean for XAU/USD. The common rule selected the historical mean. The choices were locked before the holdout. [Evaluation code](src/Python/evaluate.py) |
| 9 | Locked 2026 holdout, walk-forward evaluation, and simulated $1,000 backtests | **Complete.** Ran the January–November 2026 holdout with model choices locked before testing and ran the backtests at four transaction-cost levels. The market-specific BTC/USD model lowered mean absolute error by 0.47% versus the common model. The paired 95% interval included zero. For XAU/USD, both approaches chose the historical mean and produced identical forecasts. [Separate December market replay](exploratory/post_holdout_2026-12-09.md) |
| 10 | Report, reproducible code, and presentation | **Materials ready.** The report, slides, and notebook include the 2026 holdout conclusion. The notebook uses a private input archive. The TD class presentation is pending. [Report PDF](report/tsa-market-forecasting-report-public.pdf), [PowerPoint slides](presentation/tsa-market-forecasting-presentation.pptx), [Colab notebook](notebooks/TSA-Market-Forecasting-Colab.ipynb), [reproduction instructions](RUNBOOK.md) |

## Course deadlines

All submission deadlines are 11:59 PM Cambodia time.

- December 19, 2026. Topic, 2–3 page outline, and at least three articles for approval.
- December 26, 2026. Detailed proposal and literature review.
- January 9, 2027. Dataset, EDA, and preliminary results.
- January 18, 2027. Report (10–15 pages), source code, and slides.
- January 19–22, 2027. Presentation during TD class.

Complete each task's checks before starting dependent work. Record failed experiments as well as successful ones.
