# Learning guide

The executable R and Python scripts are the canonical research implementation. Read them in order, not as a black box.

1. [Data acquisition](../src/Python/download_data.py) and [validation](../src/Python/prepare_data.py).
2. [R characterization](../src/R/characterize.R): time plots, ACF/PACF, stationarity, trend and characteristic roots.
3. [R forecasting](../src/R/forecast.R): derive and compare classical models.
4. [Python nonlinear forecasting](../src/Python/nonlinear.py): construct past-only features, compare lag-only versus OHLC-augmented models.
5. [Evaluation](../src/Python/evaluate.py): chronological selection, lock and paired error differences; simulated P/L.
6. [Report generator](../src/Python/render_report.py): results only when real outputs exist.

Scripts are not executed notebooks. No output cells are fabricated.
