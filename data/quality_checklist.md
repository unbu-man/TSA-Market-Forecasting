# Task 2–3 data acceptance gate

- [ ] Confirm provider coverage, bid quote type, UTC timestamp convention and data-use terms.
- [ ] Record exact downloader version, source, requested bounds, file hashes and acquisition timestamp.
- [ ] Confirm each file contains timestamp/open/high/low/close and unique daily observations.
- [ ] Reject malformed or nonpositive prices, inconsistent OHLC, duplicate dates and out-of-range timestamps.
- [ ] Review gaps against actual provider trading calendars; do not forward-fill market closures.
- [ ] Confirm requested date coverage and all three chronological splits.
- [ ] Keep raw files immutable; preserve provider timestamps and record transformations.
- [ ] Define returns from consecutive observed sessions, not filled calendar days.
- [ ] Assign train/validation/test by observation date (the future target date when forecasting).
- [ ] Keep final test values out of model selection and exploratory plots.
- [ ] Review quality report and explicitly sign off before EDA.

The preparation script rejects structural defects and flags gaps of more than four calendar days for manual investigation. A gap is not automatically a missing trading session. Coverage checks are deliberately conservative and do not replace calendar verification.
