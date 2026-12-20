# Research roadmap

Updated December 20, 2026.

| Task | Deliverable | Status |
| --- | --- | --- |
| 1 | Project proposal, literature review, and lecturer approval | **The proposal records lecturer approval of the three studies.** The [proposal PDF](report/I5AMA-Group_Veasna-PRIM-Seakyarith-NGO-SUM-Devith_AMSI51TSA_Bitcoin-and-Gold_Proposal.pdf) and [editable Word copy](literature_review/TSA-Project-Proposal-Bitcoin-and-Gold.docx) include the three-study review, data timeline, and 2026 test results. The cover lists the three team members. See the [three studies](literature_review/README.md) and [evidence notes](literature_review/evidence_notes.md). [Research protocol](literature_review/research_protocol.md) |
| 2 | Daily BTC/USD and XAU/USD data with provenance | **Acquired and verified.** Both Dukascopy datasets were archived locally with source and file checksums. Permission to share them is pending. [Data sources](data/README.md) |
| 3 | Data quality, cleaning, transformations, and splits | **Complete.** Verified both trading calendars, calculated log returns, and prepared the chronological training, validation, and holdout splits. [Data preparation code](src/Python/prepare_data.py) |
| 4 | Exploratory analysis for each market | **Complete.** The [preliminary results report (PDF)](report/Jan-09-Preliminary-Results/AMSI51TSA_BTC-Gold_Preliminary-Results.pdf) and [editable Word copy](report/Jan-09-Preliminary-Results/AMSI51TSA_BTC-Gold_Preliminary-Results.docx) cover the training data, model diagnostics, and 2026 forecast errors. Raw market data remain private. [Analysis code](src/R/characterize.R) |
| 5 | Stationarity, autocovariance, trends, and roots | **Complete.** Ran stationarity tests, examined autocovariance and autocorrelation, fitted trends, and checked characteristic roots. [Derivations](mathematical_theory/derivations.md) |
| 6 | AR, MA, ARMA, and ARIMA | **Complete.** Fitted and scored the classical models using rolling forecast origins. [R forecasting code](src/R/forecast.R) |
| 7 | Incremental predictive information | **Complete.** Measured training-period mutual information and compared random forests with lagged returns alone and with added OHLC features. The added features showed no clear holdout gain. [Nonlinear forecasting code](src/Python/nonlinear.py) |
| 8 | Nonlinear forecasting and market-specific model selection | **Complete.** Ran both random forest candidates. The 2025 validation selected zero return for BTC/USD and the historical mean for XAU/USD. The common rule selected the historical mean. The choices were locked before the holdout. [Evaluation code](src/Python/evaluate.py) |
| 9 | Locked 2026 holdout, walk-forward evaluation, and simulated $1,000 backtests | **Complete.** Ran the January–November 2026 holdout with model choices locked before testing and ran the backtests at four transaction-cost levels. The market-specific BTC/USD model lowered mean absolute log-return error by 0.47% versus the common model. The paired 95% interval included zero. For XAU/USD, both approaches chose the historical mean and produced identical forecasts. The [cumulative price error graph](report/tsa-market-forecasting-report-public.pdf#page=12) compares each selected model with no-change. Bitcoin tied throughout. For gold, no-change had $33.08 less cumulative absolute error across 285 closes. [Separate December market replay](exploratory/post_holdout_2026-12-09.md) |
| 10 | Report, reproducible code, and presentation | **Materials ready.** The report, slides, and notebook include the 2026 holdout conclusion. The notebook uses a private input archive. The TD class presentation is pending. [Report PDF](report/tsa-market-forecasting-report-public.pdf), [PowerPoint slides](presentation/tsa-market-forecasting-presentation.pptx), [Colab notebook](notebooks/TSA-Market-Forecasting-Colab.ipynb), [reproduction instructions](RUNBOOK.md) |

## Course deadlines

All submission deadlines are 11:59 PM Cambodia time.

- **December 19, 2026.** Topic, Word outline and three studies. The proposal records approval of all three studies.
- **December 26, 2026.** The proposal and literature review are prepared. Complete the student IDs and lecturer field on the cover. Submit matching Word and PDF copies through the course channel.
- **January 9, 2027.** The exploratory analysis and separate preliminary results report are complete. The dataset stays private. Submit it through the course channel with the report.
- January 18, 2027. Report (10–15 pages), source code, and slides.
- January 19–22, 2027. Presentation during TD class.

Complete each task's checks before starting dependent work. Record failed experiments as well as successful ones.
