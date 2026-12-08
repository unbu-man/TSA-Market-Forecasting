# Research progress — start here

Updated: 2026-12-08

**Implementation draft, not completed empirical research.** The full pipeline source is provided through Task 10, with gates for real data and model validation. No empirical results were generated in this environment.

| Task | Status | Review |
|---|---|---|
| 1 Research foundation | Draft protocol and literature evidence; lecturer approval and full-text extraction pending | [Protocol](literature_review/research_protocol.md), [evidence](literature_review/evidence_notes.md) |
| 2 Data collection | Downloader available; actual acquisition blocked by DNS/network | [Data guide](data/README.md) |
| 3 Preparation | Validation and split code available; real quality review pending | [Acceptance gate](data/quality_checklist.md) |
| 4 EDA | Training-only R analysis drafted; unexecuted | [R script](src/R/characterize.R) |
| 5 Characterization | Derivations and diagnostic code drafted; unexecuted | [Theory](mathematical_theory/derivations.md) |
| 6 Statistical modeling | Fixed R candidate forecasts drafted; unexecuted | [Forecast script](src/R/forecast.R) |
| 7 Predictive information | Training mutual information and OHLC ablation drafted; external data optional, not acquired | [Python script](src/Python/nonlinear.py) |
| 8 Advanced modeling | RF and common/local selection lock drafted; unexecuted | [Evaluation](src/Python/evaluate.py) |
| 9 Evaluation and backtest | Metrics, paired bootstrap, cost scenarios and equity plots drafted; unexecuted | [Evaluation](src/Python/evaluate.py) |
| 10 Report and presentation | Result generator and report/slide outlines drafted; final deliverables pending real evidence | [Report](report/README.md), [Slides](presentation/README.md) |

## Next executable checkpoint

[Runbook](RUNBOOK.md). Market-data DNS failed for datafeed.dukascopy.com and other tested hosts, and Rscript is absent from the current environment. No synthetic data are used as evidence. A network-enabled machine with R is required for the actual run. Source code is unverified until the software tests and end-to-end validation succeed.

Lecturer approval, data-use terms, trading calendar confirmation, full article extraction, final report and slides remain pending. Do not mark tasks complete based on code alone.
