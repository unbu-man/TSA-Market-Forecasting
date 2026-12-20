# Data acquisition and preparation

Data source: https://www.dukascopy.com/swiss/english/marketwatch/historical/

Daily UTC bid OHLC, BTC/USD and XAU/USD, requested 2020-01-01 to 2026-11-30 inclusive. Downloader documentation: https://www.dukascopy-node.app/config/cli and https://www.dukascopy-node.app/output-formats.

## Reproduce

Install Python 3.10+ and Node.js/npm. From repo root:

```bash
python3 -m unittest discover -s tests -v
VERSION=$(npm view dukascopy-node version)
python3 src/Python/download_data.py --version "$VERSION"
python3 src/Python/prepare_data.py
```

The downloader records the exact version and hashes, refuses to overwrite raw files and waits for both instruments before saving. Verify that provider terms permit this acquisition and intended research use. Do not redistribute raw prices without confirming rights.

Outputs: data/raw/{btcusd,xauusd}.csv and manifests, separate train/validation/test processed CSVs, results/data_quality.json. Data files are ignored in Git. Do not open test prices while selecting models. Review the [acceptance gate](quality_checklist.md); calendar verification is still manual.

The [published report](../report/tsa-market-forecasting-report-public.pdf) summarizes the completed study. The original market data and individual forecasts remain private. Use the [RStudio demo](../study/START.R) for a self-contained practice run.
