# TSA Market Forecasting

**Statistical Characterization and Market-Specific Time Series Forecasting of Bitcoin and Gold**

AMSI51TSA — Time Series Forecasting, 2026–2027.

## Research objective

**Predict the next daily closing price in USD for Bitcoin (BTC/USD) and gold (XAU/USD), and test whether the forecasts beat no-change.** The no-change baseline predicts that the next close will equal the latest completed close. Compare each forecast with the actual close and check whether the model has lower mean absolute error in USD on the same sessions for each market.

The project converts predicted log returns to USD closing prices. The locked 2026 holdout compares market-specific and common model choices using log-return errors. The experiment trained on 2020–2024 data, selected models in 2025, and tested the locked models from January through November 2026. Python handles data preparation and evaluation, and R handles statistical time-series analysis.

## How the forecasts are tested

```mermaid
flowchart TD
    A["Read the latest completed daily close for BTC/USD and XAU/USD"]
    A --> B["252-session median: use recent returns to predict the next close"]
    A --> C["No-change: predict the latest close again"]
    B --> D["Save both forecasts before the next close"]
    C --> D
    D --> E["Get the actual closing price"]
    E --> F["Compare each forecast's dollar error and average it across matching sessions"]
```

## 2026 holdout and deliverables

**Complete.** The January–November 2026 test used models selected and locked before the holdout. For Bitcoin, the market-specific choice lowered mean absolute error by 0.47% compared with the common model. The 95% confidence interval included zero. For gold, both approaches chose the historical mean and produced identical forecasts.

- [Research roadmap](ROADMAP.md)
- [Report PDF](report/tsa-market-forecasting-report-public.pdf)
- [PowerPoint slides](presentation/tsa-market-forecasting-presentation.pptx)
- [Colab notebook](notebooks/TSA-Market-Forecasting-Colab.ipynb)

The notebook requires a private input archive containing the raw market data.

## Start here
- [Progress dashboard](PROGRESS.md): implementation vs evidence status.
- [Runbook](RUNBOOK.md): reproduce the gated pipeline.
- [Research protocol](literature_review/research_protocol.md) and [literature evidence](literature_review/evidence_notes.md).
- [Mathematical derivations](mathematical_theory/derivations.md), [learning guide](notebooks/README.md).
- [Experiment settings](config/experiment.json), [report outline](report/README.md), [presentation plan](presentation/README.md).
