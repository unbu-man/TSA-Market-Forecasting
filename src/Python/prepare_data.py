"""Task 3: strict data validation and return construction; standard library only."""
import csv
import hashlib
import json
import math
from datetime import date, datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
START, END = date(2020, 1, 1), date(2026, 11, 30)
FIELDS = ("open", "high", "low", "close")
SYMBOLS = ("btcusd", "xauusd")

def parse_timestamp(value):
    value = value.strip()
    if value.lstrip("-").isdigit():
        return datetime.fromtimestamp(int(value) / 1000, timezone.utc)
    ts = datetime.fromisoformat(value.replace("Z", "+00:00"))
    # Provider is requested in UTC; timezone-naive strings are interpreted accordingly.
    return ts.replace(tzinfo=timezone.utc) if ts.tzinfo is None else ts.astimezone(timezone.utc)

def split_for(day):
    if day.year <= 2024:
        return "train"
    return "validation" if day.year == 2025 else "test"

def prepare(path, start=START, end=END):
    rows, seen = [], set()
    with path.open(newline="", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)
        required = {"timestamp", *FIELDS}
        if not required.issubset(reader.fieldnames or []):
            raise ValueError(f"{path.name}: missing required columns")
        for n, raw in enumerate(reader, 2):
            try:
                ts = parse_timestamp(raw["timestamp"])
                day = ts.date()
                if not start <= day <= end:
                    raise ValueError("date outside requested period")
                if day in seen:
                    raise ValueError("duplicate daily observation")
                prices = {k: float(raw[k]) for k in FIELDS}
                if any(not math.isfinite(v) or v <= 0 for v in prices.values()):
                    raise ValueError("invalid/nonpositive price")
                if prices["low"] > min(prices["open"], prices["close"]) or prices["high"] < max(prices["open"], prices["close"]):
                    raise ValueError("inconsistent OHLC")
                seen.add(day)
                rows.append({"timestamp": ts.isoformat(), "date": day, **prices})
            except (ValueError, TypeError, OverflowError, OSError) as exc:
                raise ValueError(f"{path.name} row {n}: {exc}") from exc
    if len(rows) < 2:
        raise ValueError(f"{path.name}: fewer than two observations")
    rows.sort(key=lambda row: row["date"])
    if (rows[0]["date"] - start).days > 7 or (end - rows[-1]["date"]).days > 7:
        raise ValueError(f"{path.name}: requested boundary coverage is incomplete")
    gaps, prev, counts = [], None, {"train": 0, "validation": 0, "test": 0}
    for row in rows:
        day = row["date"]
        row["log_close"] = math.log(row["close"])
        row["log_return"] = "" if prev is None else row["log_close"] - prev["log_close"]
        row["gap_days"] = "" if prev is None else (day - prev["date"]).days
        if prev is not None and row["gap_days"] > 4:
            gaps.append({"after": str(prev["date"]), "before": str(day), "calendar_days": row["gap_days"]})
        row["split"] = split_for(day)
        counts[row["split"]] += 1
        prev = row
    report = {"file": path.name, "rows": len(rows), "first_date": str(rows[0]["date"]),
              "last_date": str(rows[-1]["date"]), "split_rows": counts, "gaps_over_four_days": gaps,
              "status": "manual_calendar_review_required", "sha256": hashlib.sha256(path.read_bytes()).hexdigest()}
    return rows, report

def main():
    raw, processed, results = ROOT / "data/raw", ROOT / "data/processed", ROOT / "results"
    pending = {}
    for symbol in SYMBOLS:
        path = raw / f"{symbol}.csv"
        manifest = json.loads((raw / f"{symbol}.manifest.json").read_text())
        if manifest.get("sha256") != hashlib.sha256(path.read_bytes()).hexdigest():
            raise ValueError(f"{symbol}: raw file does not match manifest hash")
        if (manifest.get("instrument"), manifest.get("quote"), manifest.get("timezone"), manifest.get("timeframe")) != (symbol, "bid", "UTC", "d1"):
            raise ValueError(f"{symbol}: unexpected manifest instrument/quote/timezone/timeframe")
        rows, report = prepare(path)
        if not all(report["split_rows"].values()):
            raise ValueError(f"{symbol}: one or more chronological splits empty")
        pending[symbol] = (rows, report)
    processed.mkdir(parents=True, exist_ok=True)
    results.mkdir(parents=True, exist_ok=True)
    reports = {}
    for symbol, (rows, report) in pending.items():
        for split in ("train", "validation", "test"):
            with (processed / f"{symbol}_{split}.csv").open("w", newline="") as f:
                writer = csv.DictWriter(f, fieldnames=list(rows[0]))
                writer.writeheader()
                writer.writerows(row for row in rows if row["split"] == split)
        reports[symbol] = report
    (results / "data_quality.json").write_text(json.dumps(reports, indent=2) + "\n")
    print("Structural checks passed; review actual trading calendars before EDA. Do not open test price files for model selection.")

if __name__ == "__main__":
    main()
