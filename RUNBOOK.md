# Run and review the entire research pipeline

## Reproduce the completed 2026 holdout in Colab

This run evaluates January–November 2026 using model choices locked on 2025 validation data.

1. Download the [Colab notebook](notebooks/TSA-Market-Forecasting-Colab.ipynb) from GitHub and open it in Google Colab with a CPU runtime. Use a private notebook copy.
2. In the **Run mode** cell, leave `RUN_MODE = "locked_holdout"`. Select **Runtime → Run all**.
3. At the upload prompt, select the original private `tsa_colab_inputs.zip` from your local files. It contains the approved market data, calendar review, and frozen 2025 selection lock and validation records. The upload cell should print `Verified 12 input files.` If a size or hash check fails, use a verified copy of the original archive.
4. Let the dependency, preparation, and forecast cells finish. The notebook installs the Python and R dependencies, runs the tests, checks the regenerated holdout splits, and verifies the original lock before evaluation. A successful run prints `Completed the test phase.`
5. Compare **Show metrics and figures** with the reference results below. To save a private copy, set `DOWNLOAD_RESULTS = True` in **Package or download the results** and rerun that cell. It downloads `tsa-test-results.zip`.

### Reference results

| Market | Test targets | Market-specific choice | Market-specific MAE | Common choice | Common MAE |
| --- | ---: | --- | ---: | --- | ---: |
| BTC/USD | 334 | Zero return | 0.01608821 | Historical mean | 0.01616434 |
| XAU/USD | 285 | Historical mean | 0.01267029 | Historical mean | 0.01267029 |

MAE is mean absolute error on log returns. Bitcoin’s market-specific choice reduced MAE by 0.47%. The paired 95% interval for the MAE difference was −0.00017602 to +0.00002710, which includes zero. Gold’s forecasts were identical. The [report PDF](report/tsa-market-forecasting-report-public.pdf) gives the full interpretation. R versions can differ across runtimes and lead to small numerical differences.

Keep the input archive, prepared prices, and results ZIP private. The results ZIP and notebook outputs can include forecast-level records and market-derived figures. Clear cell outputs from any notebook copy you share.

## Run a new pipeline locally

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

The local dependency specifications set minimum versions. Record the Python, R, and package versions for your run. Fix software errors without tuning model choices on holdout outcomes.

Only publish outputs permitted by data licensing; forecasts and price-containing figures can expose derived market data. Keep raw/processed prices private unless redistribution is authorized.
