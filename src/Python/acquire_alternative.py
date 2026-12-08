"""Prepare an isolated alternative research run from pinned public data sources."""
from pathlib import Path
import hashlib
import json
import urllib.request
import pandas as pd
import numpy as np

ROOT = Path(__file__).resolve().parents[2]
START, END = "2021-01-04", "2026-09-30"
SOURCES = {
    "btcusd": "https://raw.githubusercontent.com/daniegitx1/btc-price-history/709a828de2da471a11b099d7437f544834a1d2d3/data/btc_usd_daily.csv",
    "xauusd": "https://raw.githubusercontent.com/sepaulresearch/market-datasets/8a133f5bf704babc4633ed76afb4e9a85aa184ae/data/xauusd/xauusd_raw_spread_h1.csv",
}
FIELDS = ["open","high","low","close"]

def validate(d):
    if d.timestamp.duplicated().any() or not d.timestamp.is_monotonic_increasing:
        raise ValueError("Nonunique or unordered timestamps")
    if not np.isfinite(d[FIELDS].to_numpy()).all() or (d[FIELDS]<=0).any().any():
        raise ValueError("Invalid price")
    if (d.high < d[["open","close"]].max(axis=1)).any() or (d.low > d[["open","close"]].min(axis=1)).any():
        raise ValueError("Invalid OHLC")

def normalize(symbol, path):
    d=pd.read_csv(path)
    d["timestamp"]=pd.to_datetime(d["date_utc" if symbol=="btcusd" else "time"],utc=True)
    validate(d)
    d["date"]=d.timestamp.dt.strftime("%Y-%m-%d")
    d=d[d.date.between(START,END)].copy()
    excluded=[]; missing=[]
    if symbol=="xauusd":
        d=d[d.timestamp.dt.dayofweek<5]
        grouped=d.groupby("date",sort=True)
        counts=grouped.size()
        excluded=counts[counts<12].index.tolist()
        d=grouped.agg(open=("open","first"),high=("high","max"),low=("low","min"),close=("close","last")).reset_index()
        d=d[~d.date.isin(excluded)].copy()
        d["timestamp"]=pd.to_datetime(d.date,utc=True)
        expected=pd.date_range(START,END,freq="B").strftime("%Y-%m-%d")
        missing=sorted(set(expected)-set(d.date)-set(excluded))
    else:
        expected=pd.date_range(START,END,freq="D").strftime("%Y-%m-%d")
        if d.date.tolist()!=list(expected): raise ValueError("Missing BTC UTC day")
    validate(d)
    if d.date.iloc[0]!=START or d.date.iloc[-1]!=END: raise ValueError("Coverage incomplete")
    d["log_close"]=np.log(d.close);d["log_return"]=d.log_close.diff()
    d["gap_days"]=pd.to_datetime(d.date).diff().dt.days
    d["split"]=np.select([d.date<"2025-01-01",d.date<"2026-01-01"],["train","validation"],default="test")
    return d[["timestamp","date",*FIELDS,"log_close","log_return","gap_days","split"]], excluded, missing

def main():
    processed=ROOT/"data/processed"; raw=ROOT/"data/raw"; results=ROOT/"results"
    if any(processed.glob("*.csv")) or any(raw.glob("*.csv")) or (results/"selection_lock.json").exists():
        raise SystemExit("Use a fresh, isolated checkout. Never overwrite primary data.")
    raw.mkdir(exist_ok=True,parents=True);processed.mkdir(exist_ok=True,parents=True);results.mkdir(exist_ok=True)
    quality={};review={}
    for s,url in SOURCES.items():
        p=raw/f"alternative_{s}.csv"
        req=urllib.request.Request(url,headers={"User-Agent":"AMS-academic-research/1.0"})
        with urllib.request.urlopen(req,timeout=60) as response: p.write_bytes(response.read())
        d,excluded,missing=normalize(s,p)
        sha=hashlib.sha256(p.read_bytes()).hexdigest()
        for phase in ("train","validation","test"):
            d[d.split==phase].to_csv(processed/f"{s}_{phase}.csv",index=False)
        quality[s]={"source":url,"sha256":sha,"rows":len(d),"first_date":d.date.iloc[0],"last_date":d.date.iloc[-1],
                    "split_rows":d.split.value_counts().to_dict(),"excluded_short_gold_days":excluded,
                    "missing_utc_weekdays":missing,"status":"alternative_structural_checks_passed"}
        review[s]={"sha256":sha,"approved":False,"evidence":"Alternative UTC-day proxy only; provider calendar not independently verified."}
    (results/"data_quality.json").write_text(json.dumps(quality,indent=2)+"\n")
    (results/"calendar_review.json").write_text(json.dumps(review,indent=2)+"\n")
    print(json.dumps(quality,indent=2))

if __name__=="__main__": main()
