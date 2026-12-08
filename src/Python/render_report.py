"""Task 10: generate evidence-based Markdown report; refuses missing outputs."""
from pathlib import Path
import json
import pandas as pd
ROOT=Path(__file__).resolve().parents[2]
R=ROOT/"results"

def table(path,columns=None):
    d=pd.read_csv(R/path)
    if columns: d=d[columns]
    return d.to_markdown(index=False,floatfmt=".6g")

def main():
    lock=json.loads((R/"selection_lock.json").read_text())
    quality=json.loads((R/"data_quality.json").read_text())
    costs=pd.read_csv(R/"backtest.csv"); primary=costs[costs.cost_per_side==.001]
    metrics=pd.read_csv(R/"test_primary_metrics.csv")
    sections=["# Empirical results — generated from recorded experiment",
        "## Data provenance\n"+ "\n".join(f"- {s}: {q['rows']} rows, {q['first_date']} to {q['last_date']}; SHA256 {q['sha256']}" for s,q in quality.items()),
        "## Training-only statistical characterization\n"+table("training_characteristics.csv"),
        "## Validation and model selection\nCommon: "+lock["common"]+"; individual: "+str(lock["local"])+"\n\n"+table("validation_metrics.csv"),
        "## Final test: selected models and benchmarks\n"+table("test_primary_metrics.csv"),
        "## Paired MAE differences (negative favors first)\n"+table("paired_loss_comparisons.csv"),
        "## Paper trading ($1,000 per strategy per asset; 0.1% illustrative cost per side)\n"+primary.to_markdown(index=False,floatfmt=".6g"),
        "## Interpretation\n"]
    for s,g in metrics.groupby("symbol"):
        vals=g.set_index("role").mae
        sections.append(f"- {s}: local MAE {vals['local']:.6g}; common {vals['common']:.6g}; zero-return benchmark {vals['zero']:.6g}. Lower is better. A difference alone does not demonstrate statistical significance.")
    sections.extend(["## Limitations","Historical bid quotes and simulated costs are not executable live bid/ask returns. Models forecast close-to-close returns, while the strategy holds open-to-close. External predictors are not evaluated; OHLC features are internal market information. Bootstrap intervals are exploratory, unadjusted for multiple comparisons. No guarantee of future performance.\n",
        "## Figures\n"+ "\n".join(f"- [{s} forecast](../figures/evaluation/{s}_forecast.png) | [{s} equity](../figures/evaluation/{s}_equity.png)" for s in quality)])
    (ROOT/"report/empirical_results.md").write_text("\n\n".join(sections)+"\n")
if __name__=="__main__": main()
