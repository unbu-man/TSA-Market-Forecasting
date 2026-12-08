"""Tasks 7–8: lag-only versus OHLC-augmented RF; no test-driven tuning."""
import argparse
import json
from pathlib import Path
import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.feature_selection import mutual_info_regression

ROOT = Path(__file__).resolve().parents[2]

def make_features(d, lags):
    x = pd.DataFrame(index=d.index)
    for lag in lags:
        x[f"return_lag_{lag}"] = d.log_return.shift(lag)
    x["mean20"] = d.log_return.shift(1).rolling(20).mean()
    x["sd20"] = d.log_return.shift(1).rolling(20).std()
    # Target row t uses ONLY completed candles through t-1.
    x["range"] = np.log(d.high / d.low).shift(1)
    x["intraday"] = np.log(d.close / d.open).shift(1)
    x["gap"] = np.log(d.open / d.close.shift(1)).shift(1)
    return x

def main(phase):
    cfg = json.loads((ROOT/"config/experiment.json").read_text())
    results = ROOT/"results"; results.mkdir(exist_ok=True)
    out, info = [], []
    for symbol in cfg["symbols"]:
        splits = ["train","validation"] + (["test"] if phase == "test" else [])
        d = pd.concat([pd.read_csv(ROOT/f"data/processed/{symbol}_{s}.csv") for s in splits], ignore_index=True)
        if not d.date.is_monotonic_increasing or d.date.duplicated().any():
            raise ValueError("Chronology check failed")
        x = make_features(d, cfg["features_lags"])
        base = [c for c in x if c not in {"range","intraday","gap"}]
        y = d.log_return
        if phase == "validation":
            ok = (d.split=="train") & x.notna().all(axis=1) & y.notna()
            mi = mutual_info_regression(x.loc[ok],y.loc[ok],random_state=cfg["random_seed"])
            info.extend({"symbol":symbol,"feature":k,"training_mutual_information":v} for k,v in zip(x.columns,mi))
        for model, cols in [("rf_lags",base),("rf_ohlc",list(x.columns))]:
            estimator = None
            for j,i in enumerate(np.flatnonzero(d.split.eq(phase))):
                if j % cfg["rf_refit_every"] == 0:
                    hist = x.iloc[:i][cols]
                    ok = hist.notna().all(axis=1) & y.iloc[:i].notna()
                    estimator = RandomForestRegressor(n_estimators=cfg["rf_estimators"],max_depth=cfg["rf_max_depth"],
                        min_samples_leaf=cfg["rf_min_samples_leaf"],random_state=cfg["random_seed"],n_jobs=1)
                    estimator.fit(hist.loc[ok],y.iloc[:i].loc[ok])
                pred = float(estimator.predict(x.loc[[i],cols])[0])
                out.append(dict(symbol=symbol,date=d.date[i],origin=d.date[i-1],model=model,actual=y[i],
                    forecast=pred,previous_close=d.close[i-1],open=d.open[i],close=d.close[i],error_message=""))
    pd.DataFrame(out).to_csv(results/f"python_{phase}_forecasts.csv",index=False)
    if info:
        pd.DataFrame(info).to_csv(results/"training_mutual_information.csv",index=False)

if __name__ == "__main__":
    p=argparse.ArgumentParser(); p.add_argument("phase",choices=["validation","test"]); main(p.parse_args().phase)
