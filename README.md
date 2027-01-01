# Bitcoin and gold forecasting

## What is this project?

We try to predict the next eligible daily closing bid price in USD for Bitcoin (BTC/USD) and gold (XAU/USD). We compare each forecast with a simple baseline called **no-change**: it predicts that the next close will equal the latest completed close.

The project uses **R and Python**. It has a practice demo that works with made-up prices and a separate research pipeline that needs private market data.

## Get a copy

This GitHub repository is public, so cloning it does not need a token:

```bash
cd ~/Desktop
git clone https://github.com/unbu-man/TSA-Market-Forecasting.git
cd TSA-Market-Forecasting
```

If you already cloned it, update your copy with:

```bash
cd ~/Desktop/TSA-Market-Forecasting
git pull --ff-only origin main
```

## Choose what you want to do

### I want to learn the basics

Start with the RStudio demo. It uses simulated prices, so you do not need the private market data.

1. Open [study/TSA_Market.Rproj](study/TSA_Market.Rproj) in RStudio.
2. Open [study/START.R](study/START.R).
3. Run section 1 to see a simple forecast and its error. Then use **Source** to run the ten R models.
4. Read the [study guide](study/TSA_Study_Guide.pdf) as you go.

For a Python exercise, open [notebooks/TSA_Practice.ipynb](notebooks/TSA_Practice.ipynb). It also uses simulated prices.

### I want to see what code does what

| File | What it does |
| --- | --- |
| [study/R/01_data.R](study/R/01_data.R) | Keeps close dates in order and calculates log returns. |
| [study/R/02_models.R](study/R/02_models.R) | Runs benchmark, trend, AR, MA, ARMA, and ARIMA forecasts. |
| [study/Python/forests.py](study/Python/forests.py) | Tries two random-forest models. |
| [study/R/03_evaluation.R](study/R/03_evaluation.R) | Selects models with validation data and scores later forecasts. |
| [src/Python/prepare_data.py](src/Python/prepare_data.py) | Checks and prepares research data. |
| [src/Python/run_pipeline.py](src/Python/run_pipeline.py) | Runs the research pipeline. |
| [src/R/characterize.R](src/R/characterize.R) and [src/R/forecast.R](src/R/forecast.R) | Analyze the series and run classical forecasting models. |

### I want to reproduce the original 2026 study

1. Open [notebooks/TSA-Market-Forecasting-Colab.ipynb](notebooks/TSA-Market-Forecasting-Colab.ipynb) in Google Colab and select a CPU runtime.
2. Follow the [runbook](RUNBOOK.md).
3. When Colab asks, provide your **private** `tsa_colab_inputs.zip` archive. It is not stored in GitHub and will not appear after cloning.

The notebook uses Python and R. Do not upload the private archive to GitHub or share notebook outputs that contain market prices or forecast-level records.

### I want to use real market closes

The report includes one December pilot comparing a 252-session median forecast with no-change. That is only one observation per market; the multi-date prospective test is still pending. The existing live-tracking cells in the Colab notebook use the original locked choices (zero return for Bitcoin and expanding historical mean for gold). Those are a separate experiment. See the [roadmap](ROADMAP.md) for the steps and status.

## What did the original study find?

The historical experiment trained on 2020–2024, selected models using 2025, and evaluated January–November 2026. This is a historical evaluation, not proof that the models will work on future dates.

| Market | Test dates | Result against the common model | Result against no-change |
| --- | ---: | --- | --- |
| BTC/USD | 334 | The selected zero-return rule had 0.47% lower log-return MAE; the paired 95% interval included zero. | Zero return repeats the last close, so it tied no-change on every date. |
| XAU/USD | 285 | Both approaches selected the historical mean and tied. | No-change had $33.08 lower total absolute dollar error. |

MAE is the average size of a forecast error. See the [report](report/tsa-market-forecasting-report-public.pdf) for more detail.

## Files to open next

- [Project roadmap](ROADMAP.md)
- [Report](report/tsa-market-forecasting-report-public.pdf)
- [Literature review](literature_review/README.md)
- [Data sources and privacy](data/README.md)
- [Model settings](config/experiment.json)
- [Slides](presentation/tsa-market-forecasting-presentation.pptx)

Raw market files, the private Colab archive, and saved forecast logs stay outside GitHub. Keep them in a private location and provide them to Colab only when you run the research notebook.

To push your own edits, first make sure your GitHub account has write access to this repository. You can check a GitHub CLI login with `gh auth status`. Clone is public; pushing requires authentication.
