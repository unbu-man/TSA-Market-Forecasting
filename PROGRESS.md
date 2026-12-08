# Research progress — start here

Updated: 2026-12-08

| Task | Status | Review |
|---|---|---|
| 1. Research foundation | Protocol and literature evidence notes drafted; lecturer approval pending | [Protocol](literature_review/research_protocol.md), [evidence notes](literature_review/evidence_notes.md) |
| 2. Data collection | Downloader implemented; live acquisition blocked by network access in the execution environment | [Acquisition guide](data/README.md), [download script](src/Python/download_data.py) |
| 3. Data preparation | Validation and transformation code drafted; awaits verified prices | [Preparation script](src/Python/prepare_data.py), [quality checklist](data/quality_checklist.md) |
| 4–5. EDA and characterization | Not started on real data | [Course alignment](mathematical_theory/README.md) |
| 6–10. Modeling, testing, report | Not started; dependent on validated data and locked protocol | [Roadmap](ROADMAP.md) |

## Evidence and blockers

- The references were checked against publisher/research-index records on 2026-12-08. The evidence notes identify what remains to verify from complete papers.
- Attempted an HTTPS connection to datafeed.dukascopy.com; DNS resolution failed in the execution environment. No market dataset was acquired.
- The code is a reproducible acquisition/preparation implementation, not evidence that live downloading works. Run the tests and actual download in a network-enabled environment.
- No real-data EDA, predictions, model scores or backtesting profit/loss are claimed.
- Lecturer approval, complete paper extraction, provider data coverage and redistribution rights remain pending.

## Review order

1. Open this file to see task status.
2. Read the protocol and literature evidence notes.
3. Review the data pipeline and the checkpoint outputs under results/ after a real run.
4. Review the course-specific notebooks when empirical stages are complete.

Progress changes are recorded through Git commits. Do not mark an empirical phase complete until the artifacts exist and pass its checks.
