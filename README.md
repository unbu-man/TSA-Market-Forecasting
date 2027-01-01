# Bitcoin and gold forecasting

**Can we forecast the next daily closing price more accurately than repeating the last close?**

This AMSI51TSA project predicts the next eligible daily closing bid price in USD for Bitcoin (BTC/USD) and gold (XAU/USD). The no-change benchmark predicts that the next close equals the latest completed close. The original study compares twelve forecasting rules, evaluates separate versus common model choices, and uses only information available before each target session.

## What this project uses

| Part | Tools and purpose |
| --- | --- |
| Teaching demo | R and RStudio. The `study/` project uses simulated prices, so you can practice without private market data. |
| Original research pipeline | Python for acquisition, preparation, random forests, evaluation and report generation; R for classical time-series characterization and AR/MA/ARMA/ARIMA forecasts. |
| Practice notebook | Python in Jupyter or Google Colab with simulated prices. |
| Research notebook | Google Colab with Python and R. The completed historical run requires the private `tsa_colab_inputs.zip` archive. |
| Data | Daily Dukascopy bid candles. Raw market data and forecast logs are not stored in this GitHub repository. |

## Clone the project

The repository is public, so cloning it does not require a GitHub token:

```bash
cd ~/Desktop
git clone https://github.com/unbu-man/TSA-Market-Forecasting.git
cd TSA-Market-Forecasting
```

To update the same copy later, run `git pull --ff-only origin main` from inside the project folder. Cloning brings down files tracked by GitHub; it does not include the private market-data archive.

## Start with the RStudio demo

1. Download or clone the repository. Open [study/TSA_Market.Rproj](study/TSA_Market.Rproj) in RStudio.
2. Open [START.R](study/START.R). Run section 1 to forecast the next close from 100, 105 and 121. Change the actual close from 125 to 134 and watch which errors change.
3. Click **Source** to run all ten R models on simulated prices. Open `output/demo_10/training.pdf` in the study folder, then compare `validation.csv` with `test.csv`.

The default demo needs only R. Follow page 6 of the [study guide](study/TSA_Study_Guide.pdf) to add the two Python random forests. For a shorter Python exercise, open the [practice notebook](notebooks/TSA_Practice.ipynb). Both exercises work without private data.

| Explore | What to look for |
| --- | --- |
| [Data in R](study/R/01_data.R) | Turn daily closes into log returns and keep the dates in order. |
| [Models in R](study/R/02_models.R) | Read ACF and PACF plots, then compare benchmarks, trends, AR, MA, ARMA and ARIMA. |
| [Forests in Python](study/Python/forests.py) | Test whether the previous session’s price range, intraday return and opening gap help forecasts. |
| [Evaluation in R](study/R/03_evaluation.R) | Select rules by validation MASE and compare absolute errors on later sessions. |

## What the original study found

The original experiment trained on 2020–2024, selected models in 2025 and held back January–November 2026 for testing. The common rule used the historical mean of each market’s log returns.

| Market | Test sessions | Selected rule | Log-return MAE versus the common rule | Total absolute dollar error versus no-change |
| --- | ---: | --- | --- | --- |
| Bitcoin | 334 | Zero return | 0.47% lower, with a 95% interval for the difference that included zero | Tied on every date |
| Gold | 285 | Historical mean | Identical | $33.08 higher across all dates |

Bitcoin’s zero-return forecast repeats the last close. That explains why it tied no-change while slightly improving on the historical mean. For gold, no-change was closer by about $0.12 per session on average.

The [team proposal](report/I5AMA-Group_Veasna-PRIM-Seakyarith-NGO-SUM-Devith_AMSI51TSA_Bitcoin-and-Gold_Proposal.pdf) also describes a separate 252-session median pilot in December. Its results are outside the original twelve-model test.

## Research materials

- [Report](report/tsa-market-forecasting-report-public.pdf) · [Presentation](presentation/tsa-market-forecasting-presentation.pptx) · [Course roadmap and deadlines](ROADMAP.md)
- [Literature review](literature_review/README.md) · [Mathematical derivations](mathematical_theory/derivations.md) · [Model settings](config/experiment.json)
- [Reproduction instructions](RUNBOOK.md) · [Original Colab notebook](notebooks/TSA-Market-Forecasting-Colab.ipynb) · [Data requirements](data/README.md)

The original [research pipeline](src/Python/run_pipeline.py) uses R for classical forecasting and Python for preparation, random forests and evaluation. The Colab reproduction requires the private `tsa_colab_inputs.zip` archive. The study folder recomputes choices for practice and keeps its outputs separate. Keep raw quotes, private inputs and forecast logs off GitHub.

The notebook’s existing live-tracking cells use the historical locked choices (zero return for BTC/USD and expanding historical mean for XAU/USD). They are not the separate 252-session median versus no-change prospective test described in the [roadmap](ROADMAP.md). Keep the two experiments’ forecast logs and conclusions separate.
