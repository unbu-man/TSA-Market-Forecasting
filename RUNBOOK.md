# Run and review the entire research pipeline

From the repository root on a network-enabled machine with Python 3.10+, Node/npm and R installed:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
Rscript -e 'install.packages("tseries", repos="https://cloud.r-project.org")'
python -m unittest discover -s tests -v
VERSION=$(npm view dukascopy-node version)
python src/Python/download_data.py --version "$VERSION"
python src/Python/prepare_data.py
```

Review results/data_quality.json and verify the provider trading calendars using documented evidence. Copy data/calendar_review.example.json to results/calendar_review.json, record the matching hashes and the review evidence, and set approved to true only after actual review. Confirm data-use permissions.

```bash
python src/Python/run_pipeline.py validation
```

Review training characteristics, trend and root tables, training-only figures, validation forecasts and selection_lock.json. Freeze methodology. Do not use 2026 test information to choose models.

```bash
python src/Python/run_pipeline.py test
```

Review results/test_primary_metrics.csv, paired_loss_comparisons.csv, backtest.csv, figures/evaluation and report/empirical_results.md. The pipeline checks the selection lock before testing. No automatic selection changes are allowed after the holdout.

This is a draft implementation; R and network acquisition were not executable in the authoring environment. Dependencies are minimum versions, not a fully locked environment. Record Python/R/package versions at execution and fix genuine software errors without retrospectively optimizing on test outcomes.

Only publish outputs permitted by data licensing; forecasts and price-containing figures can expose derived market data. Keep raw/processed prices private unless redistribution is authorized.
