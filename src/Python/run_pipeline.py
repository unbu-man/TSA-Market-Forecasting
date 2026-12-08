"""Gated orchestration. Run from repository root; no automatic holdout opening."""
import argparse
import json
import subprocess
import sys
from pathlib import Path
from evaluate import locked

ROOT=Path(__file__).resolve().parents[2]

def gate():
    quality=json.loads((ROOT/"results/data_quality.json").read_text())
    review=json.loads((ROOT/"results/calendar_review.json").read_text())
    for symbol in ("btcusd","xauusd"):
        r=review[symbol]
        if r.get("sha256")!=quality[symbol]["sha256"] or r.get("approved") is not True or not r.get("evidence"):
            raise SystemExit(f"Calendar review incomplete for {symbol}; see data/quality_checklist.md")

def run(*args): subprocess.run(args,cwd=ROOT,check=True)

if __name__=="__main__":
    p=argparse.ArgumentParser(); p.add_argument("phase",choices=["validation","test"]); a=p.parse_args()
    gate()
    if a.phase=="validation":
        if (ROOT/"results/selection_lock.json").exists(): raise SystemExit("Validation is locked; preserve prior experiment.")
        run("Rscript","src/R/characterize.R")
    else:
        locked()
    run("Rscript","src/R/forecast.R",a.phase)
    run(sys.executable,"src/Python/nonlinear.py",a.phase)
    run(sys.executable,"src/Python/evaluate.py",a.phase)
    if a.phase=="test": run(sys.executable,"src/Python/render_report.py")
