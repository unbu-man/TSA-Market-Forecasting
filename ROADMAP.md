# TSA Market Forecasting project roadmap

Updated December 30, 2026.

This roadmap follows the project from data import through a prospective test on new market closes. Its prediction target is the next eligible daily closing bid price in USD. The real-market forecast test compares a 252-session median log-return forecast with a no-change forecast. It does not require placing trades.

## Workflow

```mermaid
flowchart TD
    A[Import dated BTC/USD and XAU/USD bid candles] --> B[Record source, UTC convention, and provenance]
    B --> C[Check dates, calendars, gaps, duplicates, units, and prices]
    C --> D[Clean and transform; create log returns and chronological splits]
    D --> E[Explore each market and check time-series assumptions]
    E --> F[Fit candidate models using training data]
    F --> G[Choose models using validation data only and freeze choices]
    G --> H[Evaluate historical holdout against stated baselines]
    H --> I[Freeze a separate prospective-test protocol]
    I --> J[Before each eligible close, save median and no-change forecasts]
    J --> K[After the close, save the actual from the same source]
    K --> L[Score paired errors separately for BTC and gold]
    L --> M[Report sample size, MAE, wins/ties/losses, uncertainty, and limits]
    H --> N[Optional: evaluate a separate paper-trading rule]
```

## Files to open while following the roadmap

| Roadmap part | Start with this file | What you can learn there |
| --- | --- | --- |
| Project question and scope | [Proposal (Word)](literature_review/TSA-Project-Proposal-Bitcoin-and-Gold.docx) | The research question, aims, hypotheses, and planned study. |
| Research evidence | [Three-study guide](literature_review/README.md) and [literature evidence notes](literature_review/evidence_notes.md) | What the reviewed studies did and how they relate to this project. |
| Data source and provenance | [Data guide](data/README.md) | Source, instrument, date coverage, archive notes, and data privacy. |
| Data checks and calendars | [Quality checklist](data/quality_checklist.md) and [calendar review record](data/calendar_review.example.json) | What to check before fitting models and how calendar closures and gaps should be handled. |
| Import and preparation | [Data download script](src/Python/download_data.py) and [preparation script](src/Python/prepare_data.py) | How data are acquired, checked, transformed, and split chronologically. |
| Time-series analysis | [R characterization](src/R/characterize.R) and [R forecasting](src/R/forecast.R) | Training-only diagnostics and classical time-series forecasts. |
| Nonlinear models and selection | [Nonlinear models](src/Python/nonlinear.py) and [model evaluation](src/Python/evaluate.py) | Random-forest candidates, validation scoring, and model selection. |
| Historical replay | [December replay notes](exploratory/post_holdout_2026-12-09.md) | A separate replay after the locked 2026 holdout. |
| Current report and findings | [Word report with learning guide](report/tsa-market-forecasting-report-learning-edition.docx) | Full report plus plain-language explanations of the methods and results. |
| Forward-test protocol | The 252-session median versus no-change procedure is specified in this roadmap’s stages 9–13 and daily checklist. | How to save each forecast before its target close and score it afterward. |
| Run the analysis | [Colab notebook](notebooks/TSA-Market-Forecasting-Colab.ipynb), [pipeline entry point](src/Python/run_pipeline.py), and [runbook](RUNBOOK.md) | How to reproduce the existing pipeline and inspect its outputs. Note: the notebook’s current live-tracking cell uses the locked historical choices (BTC zero return and gold expanding mean); it is a separate experiment from the 252-session median test. |

The GitHub-facing project intentionally does not link to raw price files or private forecast logs. Those files are kept private.

## Stage-by-stage status and next work

| Stage | What to do | Status and project evidence |
| --- | --- | --- |
| 1. State the research question | Predict the next eligible daily closing bid price in USD for BTC/USD and XAU/USD. Ask whether a model is more accurate than no-change. | **Complete.** The proposal and report define the target and benchmark. |
| 2. Import and document data | Acquire daily bid OHLC candles. Record source, instrument, date range, timestamps, time zone, and file hashes. Keep licensed raw files private. | **Complete locally.** Dukascopy data and provenance are documented in [data/README.md](data/README.md). The modeling splits use 2020–2024 for training, 2025 for validation, and January–November 2026 for the historical holdout. Sharing rights remain a separate check. |
| 3. Check and prepare data | Reconcile each market calendar; find duplicate dates, gaps, invalid OHLC values, and missing closes. Use the next eligible session for gold. Create log returns and chronological train, validation, and holdout splits. | **Complete.** Calendar review, quality checks, transformations, and splits are recorded in the project. |
| 4. Explore the series | Plot each market’s prices and returns separately. Review volatility, trends, stationarity, ACF/PACF, and roots using training data. | **Complete.** See the [preliminary results report](report/Jan-09-Preliminary-Results/AMSI51TSA_BTC-Gold_Preliminary-Results.pdf) and [R characterization code](src/R/characterize.R). |
| 5. Fit candidate models | Fit the planned benchmark, AR/MA/ARMA/ARIMA, trend, and nonlinear candidates using only information available at each forecast origin. Check residuals and record candidate results. | **Complete for the historical study.** The report includes classical and nonlinear candidates; see [R forecasting code](src/R/forecast.R) and [Python evaluation code](src/Python/evaluate.py). |
| 6. Select and lock | Use validation dates to choose market-specific models and the common model. Save the lock before evaluating the holdout. | **Complete for the historical study.** The market-specific choices were zero return for BTC and historical mean for XAU; the common choice was historical mean. |
| 7. Evaluate the historical holdout | Walk forward through January–November 2026 and compare forecasts on matching target dates. Report metrics by market and distinguish the model comparison from no-change. | **Complete as a historical evaluation.** There were 334 BTC and 285 gold targets. BTC’s market-specific model had 0.47% lower log-return MAE than the common model, but its paired interval included zero. Gold’s choices and forecasts were identical. This is historical evidence, not a new forward test. |
| 8. Keep paper trading separate | If studying a $1,000 strategy, specify positions, execution prices, fees, and timing separately from the closing-price forecast. | **Historical simulation complete.** The report contains simulated results. These do not establish live forecast accuracy or live profitability. |
| 9. Freeze the prospective test | Fix the source and close convention, the 252-session median formula, no-change benchmark, eligibility rules, forecast log fields, scoring formulas, and a collection cutoff before collecting the new sample. | **Protocol drafted; freeze still needed before a new sample.** The December 14 pair is a pre-close pilot, not a completed prospective study. |
| 10. Issue and preserve forecasts | After a completed origin close, save both next-close forecasts before the target close. Store issue time, origin close, target session, model version, and forecasts. Never overwrite a saved prediction after seeing the outcome. | **Next live-test activity.** Keep the forecast log and any price-bearing output private. |
| 11. Record actual closes | After each target session is complete, record the actual close from the same source and convention. Leave gold closure dates unscored instead of inventing prices. | **Pending new prospective observations.** Preserve source timestamps and explain delayed or excluded targets. |
| 12. Score each market separately | On identical target dates, compute absolute USD error for each method, MAE, paired error difference, wins/ties/losses, and cumulative paired difference. Report sample size and missing dates. | **Pending a multi-date prospective sample.** One pilot observation per market is too little to conclude that either method wins. |
| 13. Interpret and report | Use the preselected cutoff. Describe the effect size and uncertainty. If evidence is unclear, say it is inconclusive. Keep conclusions limited to the source, close definition, markets, and dates tested. | **Pending the prospective sample.** The result may be descriptive if the sample is short; do not tune the locked rule after seeing outcomes. |

## Daily operating checklist for the prospective test

1. Confirm that the last origin close is complete and eligible.
2. Produce and save the 252-session median and no-change forecasts before the target close.
3. Record the UTC issue time, origin close, target session, source, and model version.
4. After the target closes, save the actual close and source timestamp.
5. Check that both methods have a forecast and actual on that same target; retain and explain missing cases.
6. Update private paired-error results without changing past forecasts.

## How to decide what the evidence says

- **Median MAE lower:** the median was more accurate on average in the observed sample. State the size of the difference and uncertainty before calling it a reliable improvement.
- **No-change MAE lower:** no-change was more accurate on average in that sample.
- **Differences small or uncertainty broad:** call the comparison inconclusive and continue the prespecified collection or report the limitation.
- **Trading question:** run a separate paper test with executable bid/ask prices, timing, fees, slippage, and position rules. Forecast accuracy alone does not establish a profitable trading strategy.

## Course and approval status

- The user has confirmed that the lecturer approved all three reviewed papers. Full proposal approval is not separately confirmed in the project files.
- The January 9 preliminary analysis and the historical holdout are complete.
- The final report and presentation materials are prepared; the course presentation remains an upcoming deliverable.
- The prospective multi-date real-market forecast test is still pending. The December 14 pair is only a pilot.

Course deadlines previously recorded in the project: December 19, 2026 for topic/outline/articles and lecturer approval; December 26, 2026 for proposal; January 9, 2027 for preliminary results; January 18, 2027 for report, code, and slides; January 19–22, 2027 for presentation. Check the course instructions for any updates.

## Key project files

- [Historical report PDF](report/tsa-market-forecasting-report-public.pdf)
- [Colab notebook](notebooks/TSA-Market-Forecasting-Colab.ipynb)
- [Runbook](RUNBOOK.md)
- [Data provenance](data/README.md)

Keep raw market data, forecast logs, and price-bearing result files private unless redistribution is authorized. This roadmap does not claim that the multi-date prospective test is already complete.
