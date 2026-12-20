"""Predict a market's log returns with two forests. The R script supplies one table."""
import argparse
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestRegressor


def features(data):
    """A row for target i can use only sessions up to i-1."""
    r = data.log_return
    x = pd.DataFrame({f"lag_{k}": r.shift(k) for k in (1, 2, 3, 5, 10)})
    x["mean20"] = r.shift(1).rolling(20).mean()
    x["sd20"] = r.shift(1).rolling(20).std()
    x["range"] = np.log(data.high / data.low).shift(1)
    x["intraday"] = np.log(data.close / data.open).shift(1)
    x["gap"] = np.log(data.open / data.close.shift(1)).shift(1)
    return x


def predict_phase(data, phase):
    if not data.day.is_monotonic_increasing or data.day.duplicated().any():
        raise ValueError("Expected unique dates in order")
    if phase == "validation" and (data.split == "test").any():
        raise ValueError("Exclude test rows before validation")
    targets = np.flatnonzero(data.split.eq(phase))
    if not len(targets):
        raise ValueError("No target rows")
    x = features(data)
    y = data.log_return
    forecasts = pd.DataFrame({"day": data.day.iloc[targets].to_numpy()})
    base = x.drop(columns=["range", "intraday", "gap"])

    for name, inputs in (("rf_lags", base), ("rf_ohlc", x)):
        predictions = []
        for step, i in enumerate(targets):
            if step % 20 == 0:
                history = inputs.iloc[:i]
                outcomes = y.iloc[:i]
                usable = history.notna().all(axis=1) & outcomes.notna()
                model = RandomForestRegressor(
                    n_estimators=100, max_depth=5, min_samples_leaf=10,
                    random_state=2026, n_jobs=1,
                )
                model.fit(history.loc[usable], outcomes.loc[usable])
            predictions.append(model.predict(inputs.iloc[[i]])[0])
        forecasts[name] = predictions
    return forecasts


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("phase", choices=["validation", "test"])
    parser.add_argument("source", type=Path)
    parser.add_argument("destination", type=Path)
    args = parser.parse_args()
    frame = pd.read_csv(args.source, dtype={"day": str})
    predict_phase(frame, args.phase).to_csv(args.destination, index=False)
