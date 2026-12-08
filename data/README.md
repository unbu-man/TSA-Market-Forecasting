# Data acquisition (Task 2)

Candidate source: https://www.dukascopy.com/swiss/english/marketwatch/historical/

From repository root, with Node.js/npm installed, use the proposed downloader commands (verify options against `npx dukascopy-node --help` first):

```sh
npx dukascopy-node -i btcusd -from 2020-01-01 -to 2026-12-01 -t d1 -f csv -dir ./data/raw --retries 3
npx dukascopy-node -i xauusd -from 2020-01-01 -to 2026-12-01 -t d1 -f csv -dir ./data/raw --retries 3
```

Record provider, instrument, bid/ask quote convention, time zone, downloader version, acquisition time, date coverage and redistribution terms in a manifest. Verify end date is no later than 2026-11-30. Preserve original files unchanged and do not commit raw prices until redistribution rights are confirmed. Provider volume is not global volume. No synthetic data substitutes for actual market data.

Before modeling: check coverage, duplicates, timestamps, OHLC consistency, missing sessions and price anomalies; keep each asset's calendar. Do not inspect final holdout behavior for model selection.
