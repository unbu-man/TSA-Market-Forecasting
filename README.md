# TSA Market Forecasting

**Statistical Characterization and Market-Specific Time Series Forecasting of Bitcoin and Gold**

AMSI51TSA — Time Series Forecasting, 2026–2027.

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

## Research objective
Investigate whether market-specific model-family selection improves held-out one-session-ahead log-return forecasts over a common model-family rule and a naïve forecast. Use Python for collection, preparation, nonlinear features and evaluation; R for statistical TSA. Chronological training 2020–2024, validation 2025, final test January–November 2026.
