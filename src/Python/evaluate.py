"""Tasks 8–9: strict completeness checks, validation lock, final evaluation and paper trading."""
import argparse
import hashlib
import json
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT=Path(__file__).resolve().parents[2]
RESULTS=ROOT/"results"
CFG=ROOT/"config/experiment.json"

def digest(path): return hashlib.sha256(path.read_bytes()).hexdigest()
def cfg(): return json.loads(CFG.read_text())

def fingerprints():
    paths=[CFG,ROOT/"src/R/forecast.R",ROOT/"src/Python/nonlinear.py",ROOT/"src/Python/evaluate.py",
        ROOT/"src/Python/run_pipeline.py",RESULTS/"calendar_review.json",RESULTS/"data_quality.json"]
    paths += [ROOT/f"data/processed/{s}_{p}.csv" for s in cfg()["symbols"] for p in ("train","validation")]
    paths += [RESULTS/f"{lang}_validation_forecasts.csv" for lang in ("r","python")]
    return {str(p.relative_to(ROOT)):digest(p) for p in paths}

def load(phase):
    df=pd.concat([pd.read_csv(RESULTS/f"{lang}_{phase}_forecasts.csv") for lang in ("r","python")],ignore_index=True)
    if df.duplicated(["symbol","date","model"]).any(): raise ValueError("Duplicate forecast keys")
    if set(df.symbol)!=set(cfg()["symbols"]): raise ValueError("Unexpected symbols")
    for s,g in df.groupby("symbol"):
        expected=pd.read_csv(ROOT/f"data/processed/{s}_{phase}.csv")
        if not (g.origin<g.date).all(): raise ValueError("Invalid forecast origin")
        if set(g.model)!=set(cfg()["candidates"]): raise ValueError("Missing candidates")
        for m,h in g.groupby("model"):
            h=h.sort_values("date")
            if h.date.tolist()!=expected.date.tolist(): raise ValueError(f"Missing forecast dates: {s}/{m}")
            if not np.allclose(h.actual,expected.log_return,rtol=1e-9,atol=1e-12): raise ValueError("Target mismatch")
    return df

def scale(s):
    r=pd.read_csv(ROOT/f"data/processed/{s}_train.csv").log_return.dropna()
    v=float(r.diff().abs().dropna().mean())
    if not np.isfinite(v) or v<=0: raise ValueError("Invalid training MASE scale")
    return v

def metrics(g,s):
    if not np.isfinite(g.forecast).all():
        return dict(n=len(g),valid=False,mae=np.nan,rmse=np.nan,mase=np.nan,direction=np.nan,price_mae=np.nan)
    e=g.actual-g.forecast
    return dict(n=len(g),valid=True,mae=e.abs().mean(),rmse=np.sqrt((e**2).mean()),mase=e.abs().mean()/scale(s),
        direction=(np.sign(g.actual)==np.sign(g.forecast)).mean(),
        price_mae=(g.close-g.previous_close*np.exp(g.forecast)).abs().mean())

def scores(df):
    return pd.DataFrame([dict(symbol=s,model=m,**metrics(g,s)) for (s,m),g in df.groupby(["symbol","model"])])

def select():
    df=load("validation"); table=scores(df)
    table.to_csv(RESULTS/"validation_metrics.csv",index=False)
    ok=table[table.valid]
    common=ok.groupby("model").filter(lambda g:len(g)==len(cfg()["symbols"])).groupby("model").mase.mean()
    if common.empty: raise ValueError("No eligible common models")
    common_name=common.sort_index().sort_values(kind="stable").index[0]
    local={s:g.sort_values(["mase","model"]).iloc[0].model for s,g in ok.groupby("symbol")}
    if set(local)!=set(cfg()["symbols"]): raise ValueError("No eligible local model")
    lock=dict(common=common_name,local=local,fingerprints=fingerprints())
    lock_path=RESULTS/"selection_lock.json"
    if lock_path.exists() and json.loads(lock_path.read_text())!=lock: raise ValueError("Selection lock already differs; preserve old experiment")
    lock_path.write_text(json.dumps(lock,indent=2)+"\n")
    return lock

def locked():
    lock=json.loads((RESULTS/"selection_lock.json").read_text())
    if lock["fingerprints"]!=fingerprints(): raise ValueError("Inputs or model code changed after validation lock")
    return lock

def block_ci(diff):
    # Circular moving-block bootstrap; approximate paired MAE difference interval.
    c=cfg(); rng=np.random.default_rng(c["random_seed"]); x=np.asarray(diff,float); n=len(x)
    if n<2*c["block_length"] or not np.isfinite(x).all(): return np.nan,np.nan
    L=c["block_length"]; k=int(np.ceil(n/L))
    samples=[]
    for _ in range(c["bootstrap_replicates"]):
        idx=(rng.integers(0,n,size=k)[:,None]+np.arange(L))%n
        samples.append(x[idx.ravel()[:n]].mean())
    return np.quantile(samples,[.025,.975])

def equity(g,cost,kind):
    # Each signal is set at previous close; enter next open, exit same close.
    # Bid candles are a proxy; cost per side is a scenario, not measured spread.
    capital=cfg()["initial_capital"]
    if kind=="cash": return np.full(len(g),capital)
    if kind=="buy_hold":
        values=capital*(1-cost)*g.close.to_numpy()/g.open.iloc[0]
        values[-1]*=1-cost
        return values
    if not np.isfinite(g.forecast).all(): raise ValueError("Missing selected forecasts")
    exposure=g.forecast.to_numpy()>0
    gross=g.close.to_numpy()/g.open.to_numpy()
    factor=np.where(exposure,gross*(1-cost)**2,1.0)
    return capital*np.cumprod(factor)

def drawdown(values):
    path=np.r_[cfg()["initial_capital"],values]
    return float(np.min(path/np.maximum.accumulate(path)-1))

def final():
    lock=locked(); df=load("test"); table=scores(df)
    table.to_csv(RESULTS/"test_metrics_all_candidates.csv",index=False)
    primary=[]; comparisons=[]; backtest=[]
    figdir=ROOT/"figures/evaluation"; figdir.mkdir(parents=True,exist_ok=True)
    for s in cfg()["symbols"]:
        sub=df[df.symbol==s]; curves={}
        variants={"local":lock["local"][s],"common":lock["common"],"zero":"zero","mean":"mean","momentum":"momentum","rf_lags":"rf_lags","rf_ohlc":"rf_ohlc"}
        for role,m in variants.items():
            g=sub[sub.model==m].sort_values("date")
            stats=metrics(g,s); primary.append(dict(symbol=s,role=role,model=m,**stats))
            if not stats["valid"]:
                if role in {"local","common"}: raise ValueError("Selected model failed in final test; report failure, do not reselect")
                continue
            for cost in cfg()["cost_per_side"]:
                v=equity(g,cost,role)
                backtest.append(dict(symbol=s,strategy=role,model=m,cost_per_side=cost,final_equity=v[-1],profit_loss=v[-1]-cfg()["initial_capital"],max_drawdown=drawdown(v)))
                if cost==cfg()["primary_cost_per_side"]: curves[role]=v
        for role in ["cash","buy_hold"]:
            g=sub[sub.model=="zero"].sort_values("date")
            for cost in cfg()["cost_per_side"]:
                v=equity(g,cost,role)
                backtest.append(dict(symbol=s,strategy=role,model=role,cost_per_side=cost,final_equity=v[-1],profit_loss=v[-1]-cfg()["initial_capital"],max_drawdown=drawdown(v)))
                if cost==cfg()["primary_cost_per_side"]: curves[role]=v
        for a,b in [("local","common"),("local","zero"),("rf_ohlc","rf_lags")]:
            g=sub[sub.model==variants[a]].sort_values("date")
            h=sub[sub.model==variants[b]].sort_values("date")
            delta=np.abs(g.actual.to_numpy()-g.forecast.to_numpy())-np.abs(h.actual.to_numpy()-h.forecast.to_numpy())
            lo,hi=block_ci(delta)
            comparisons.append(dict(symbol=s,comparison=f"{a} minus {b}",mae_difference=np.mean(delta),ci_low=lo,ci_high=hi))
        g=sub[sub.model==variants["local"]].sort_values("date")
        dates=pd.to_datetime(g.date)
        fig,ax=plt.subplots(figsize=(11,4))
        ax.plot(dates,g.actual,label="Actual return"); ax.plot(dates,g.forecast,label="Local forecast",alpha=.8)
        ax.legend(); ax.set_title(f"{s} one-session-ahead return"); fig.autofmt_xdate(); fig.tight_layout()
        fig.savefig(figdir/f"{s}_forecast.png"); plt.close(fig)
        fig,ax=plt.subplots(figsize=(11,5))
        for name,v in curves.items(): ax.plot(dates,v,label=name)
        ax.legend(ncol=2); ax.set_ylabel("USD"); ax.set_title(f"{s} equity; illustrative costs"); fig.autofmt_xdate(); fig.tight_layout()
        fig.savefig(figdir/f"{s}_equity.png"); plt.close(fig)
    pd.DataFrame(primary).to_csv(RESULTS/"test_primary_metrics.csv",index=False)
    pd.DataFrame(comparisons).to_csv(RESULTS/"paired_loss_comparisons.csv",index=False)
    pd.DataFrame(backtest).to_csv(RESULTS/"backtest.csv",index=False)

if __name__=="__main__":
    p=argparse.ArgumentParser(); p.add_argument("phase",choices=["validation","test"]); a=p.parse_args()
    select() if a.phase=="validation" else final()
