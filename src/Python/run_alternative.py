"""Run exploratory alternative study only, without misrepresenting calendar approval."""
from pathlib import Path
import subprocess
import sys
import json
ROOT=Path(__file__).resolve().parents[2]
def run(*args): subprocess.run(args,cwd=ROOT,check=True)
def main():
    run(sys.executable,"src/Python/acquire_alternative.py")
    cfg=json.loads((ROOT/"config/experiment.json").read_text())
    cfg["test_end"]="2026-09-30"
    cfg["version"]="alternative-1.0"
    cfg["notes"]="Alternative UTC-day proxies; see exploratory/PROTOCOL.md."
    (ROOT/"config/experiment.json").write_text(json.dumps(cfg,indent=2)+"\n")
    run("Rscript","src/R/characterize.R")
    for phase in ("validation","test"):
        if phase=="test":
            from evaluate import locked
            locked()
        run("Rscript","src/R/forecast.R",phase)
        run(sys.executable,"src/Python/nonlinear.py",phase)
        run(sys.executable,"src/Python/evaluate.py",phase)
    run(sys.executable,"src/Python/render_report.py")
    report=ROOT/"report/empirical_results.md"
    report.write_text("# EXPLORATORY ALTERNATIVE DATA — not the primary proposal\n\nSource: Bitstamp exchange traded candles and Sepaul Research (2026), CC BY 4.0 gold CFD bid hourly quotes aggregated to UTC weekdays. 2021-01-04 through 2026-09-30. See exploratory/PROTOCOL.md. Calendar not independently verified.\n\n"+report.read_text().replace("Historical bid quotes","Mixed exchange trade and OTC bid quotes"))
if __name__=="__main__": main()
