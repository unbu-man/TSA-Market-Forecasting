# Research progress

Updated December 11, 2026.

**The locked January–November 2026 holdout is complete.** The market-specific choice for BTC/USD lowered mean absolute forecast error by 0.47% compared with the common model. The paired 95% confidence interval included zero. For XAU/USD, both approaches chose the historical mean and produced identical forecasts.

| Task | Status | Evidence and materials |
| --- | --- | --- |
| 1 Research foundation | **Ready for review.** The protocol, literature review, and approval outline are drafted. | [Research protocol](literature_review/research_protocol.md), [Literature evidence](literature_review/evidence_notes.md) |
| 2 Data collection | **Acquired and verified.** The BTC/USD and XAU/USD datasets were archived privately with source records and checksums. | [Data guide](data/README.md) |
| 3 Preparation | **Complete.** Verified both trading calendars and prepared the chronological splits and log returns. | [Data preparation](src/Python/prepare_data.py) |
| 4 Exploratory analysis | **Complete.** Produced training-period diagnostics and rolling-volatility plots for both markets. | [R analysis](src/R/characterize.R) |
| 5 Statistical characterization | **Complete.** Ran stationarity tests, examined autocovariance and autocorrelation, fitted trends, and checked characteristic roots. | [Mathematical derivations](mathematical_theory/derivations.md) |
| 6 Statistical forecasting | **Complete.** Fitted and scored the AR, MA, ARMA, and ARIMA candidates using rolling forecast origins. | [R forecasting code](src/R/forecast.R) |
| 7 Predictive information | **Complete.** Measured training-period mutual information. Adding OHLC features to the random forest did not clearly improve holdout accuracy. | [Nonlinear forecasting code](src/Python/nonlinear.py) |
| 8 Market-specific selection | **Complete.** Locked the market-specific and common model choices using the 2025 validation results. | [Evaluation code](src/Python/evaluate.py) |
| 9 Locked 2026 holdout and paper trading | **Complete.** Ran the January–November holdout and simulated $1,000 backtests at four transaction-cost levels. | [Report results](report/tsa-market-forecasting-report-public.pdf) |
| 10 Report, code, and presentation | **Materials ready.** The report, slides, and notebook include the holdout conclusion. | [Report PDF](report/tsa-market-forecasting-report-public.pdf), [PowerPoint slides](presentation/tsa-market-forecasting-presentation.pptx), [Colab notebook](notebooks/TSA-Market-Forecasting-Colab.ipynb), [Runbook](RUNBOOK.md) |

## Still pending

- Group and lecturer approval of the research materials.
- Confirmation of redistribution rights before any sharing of raw BTC/USD or XAU/USD data. The raw inputs are private and the Colab notebook requires a private input archive.
- TD class presentation, scheduled for January 19–22, 2027.

See the [research roadmap](ROADMAP.md) for course deadlines.
