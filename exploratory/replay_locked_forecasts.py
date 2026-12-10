"""Score the frozen zero and mean rules on completed post-holdout bid bars."""

import argparse
import csv
from datetime import date, datetime, time, timezone
from itertools import pairwise
import json
import math
from pathlib import Path
from statistics import fmean

from src.Python.evaluate import ROOT, cfg, digest, locked
from src.Python.prepare_data import parse_timestamp


def read_new_closes(path, holdout_end, through):
    closes = []
    previous = holdout_end
    with path.open(encoding="utf-8-sig", newline="") as source:
        reader = csv.DictReader(source)
        if not {"timestamp", "close"}.issubset(reader.fieldnames or ()):
            raise ValueError(f"{path.name} needs timestamp and close columns.")
        for row in reader:
            stamp = parse_timestamp(row["timestamp"])
            if stamp.time() != time.min or stamp.date() <= previous:
                raise ValueError(f"{path.name} needs unique, increasing UTC-date bars after the holdout.")
            previous = stamp.date()
            if previous <= through:
                close = float(row["close"])
                if not math.isfinite(close) or close <= 0:
                    raise ValueError(f"{path.name} has an invalid close on {previous}.")
                closes.append((previous, close))
    if not closes:
        raise ValueError(f"{path.name} has no bars through {through}.")
    return closes


def replay(history, actuals, local, common):
    if {local, common} - {"zero", "mean"}:
        raise ValueError("The frozen rule must be either zero or mean.")
    past_returns = [math.log(close) - math.log(previous)
                    for (_, previous), (_, close) in pairwise(history)]
    origin, previous_close = history[-1]
    rows = []
    for target, actual_close in actuals:
        forecasts = {"zero": 0.0, "mean": fmean(past_returns)}
        actual_return = math.log(actual_close) - math.log(previous_close)
        rows.append({
            "origin": origin.isoformat(),
            "target": target.isoformat(),
            "origin_bid_close": previous_close,
            "actual_bid_close": actual_close,
            "actual_log_return": actual_return,
            "market_specific_return": forecasts[local],
            "common_return": forecasts[common],
        })
        past_returns.append(actual_return)
        origin, previous_close = target, actual_close
    return rows


def score(rows, forecast_field):
    log_errors = [abs(row["actual_log_return"] - row[forecast_field]) for row in rows]
    price_errors = [abs(row["actual_bid_close"] - row["origin_bid_close"] * math.exp(row[forecast_field]))
                    for row in rows]
    return {"log_return_mae": fmean(log_errors), "bid_close_mae_usd": fmean(price_errors)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--market-data", required=True, type=Path,
                        help="Directory with BTC/USD and XAU/USD in btcusd.csv and xauusd.csv.")
    parser.add_argument("--through", required=True, type=date.fromisoformat,
                        help="Last completed UTC date to score (YYYY-MM-DD).")
    parser.add_argument("--details-out", type=Path,
                        help="New private JSON path for paired predictions and observed closes.")
    args = parser.parse_args()
    config = cfg()
    holdout_end = date.fromisoformat(config["test_end"])
    if not holdout_end < args.through < datetime.now(timezone.utc).date():
        parser.error("--through must be a completed UTC day after the original holdout.")
    lock = locked()
    quality = json.loads((ROOT / "results/data_quality.json").read_text())
    summary, details = {}, {}
    for symbol in config["symbols"]:
        raw = ROOT / "data" / "raw" / f"{symbol}.csv"
        if digest(raw) != quality[symbol]["sha256"]:
            raise ValueError(f"{symbol} does not match the original data-quality snapshot.")
        with raw.open(encoding="utf-8-sig", newline="") as archive:
            history = [(parse_timestamp(row["timestamp"]).date(), float(row["close"]))
                       for row in csv.DictReader(archive)]
        if len(history) < 2 or history[-1][0] != holdout_end:
            raise ValueError(f"{symbol} history must end on {holdout_end}.")
        actuals = read_new_closes(args.market_data / f"{symbol}.csv", holdout_end, args.through)
        rows = replay(history, actuals, lock["local"][symbol], lock["common"])
        details[symbol] = rows
        summary[symbol] = {
            "sessions": len(rows),
            "first_target": rows[0]["target"],
            "last_target": rows[-1]["target"],
            "market_specific": {"model": lock["local"][symbol], **score(rows, "market_specific_return")},
            "common": {"model": lock["common"], **score(rows, "common_return")},
        }
    if args.details_out:
        with args.details_out.open("x", encoding="utf-8") as output:
            json.dump(details, output, indent=2)
            output.write("\n")
    print(json.dumps({"through_utc": args.through.isoformat(), "instruments": summary}, indent=2))


if __name__ == "__main__":
    main()
