# December 2026 market replay

On December 1–9, 2026, the locked Bitcoin forecast had 0.18% lower mean absolute error (MAE) than the common historical-mean rule. Gold tied because both rules used the same historical mean.

| Market | Completed UTC bars | Market-specific pick | Market-specific MAE | Common MAE |
| --- | ---: | --- | ---: | ---: |
| BTC/USD | 9 | Zero return | 5.4682% | 5.4783% |
| XAU/USD | 8 | Historical mean | 1.2220% | 1.2220% |

MAE is measured on close-to-close log returns and expressed as a percentage. The test covers 17 observations across the two markets. This walk-forward replay was run after the observed bars closed. The small sample supports a descriptive comparison only.

## Data and forecast timing

Actual closes came from Dukascopy bid-minute data. The last active minute on each completed UTC date supplied that day's close. I verified the November 30 boundary against the original archive. Bitcoin had nine active dates. Gold had eight, including the December 6 Sunday reopening. December 10 was still in progress. [Dukascopy data export](https://www.dukascopy.com/api/data/get/historical-data-export), [provider trading sessions](https://wiki.dukascopy.com/en/page/preview/?url=/development/data-export/trading-sessions)

The comparison reused the original model-selection lock. Each replayed forecast uses the previous active close and the history available through that close. The expanding historical mean incorporates a new return only after that date is scored. The replay reproduced the original R zero-return and mean forecasts to within 10⁻¹⁴ on all 619 holdout targets, and a timing check confirmed that changing a realized close affects only subsequent forecasts.

## Reproduce the comparison

Use the original local raw archive and validation-lock files. Prepare a folder with btcusd.csv and xauusd.csv, each with timestamp and close columns. Supply UTC-midnight labels and a bid close for every active date after the holdout through the requested cutoff. The [replay script](replay_locked_forecasts.py) verifies the frozen lock and prior raw archive before scoring.

```sh
python -m exploratory.replay_locked_forecasts --market-data data/processed/post_holdout --through 2026-12-09
```

To save day-by-day predicted and observed closes locally, supply a new path with `--details-out` under the Git-ignored `data/processed/` directory.
