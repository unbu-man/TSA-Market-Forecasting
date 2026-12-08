"""Task 2: download UTC bid daily candles without overwriting raw files."""
import argparse
import hashlib
import json
import shutil
import subprocess
import tempfile
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
START, END_EXCLUSIVE = "2020-01-01", "2026-12-01"
SYMBOLS = ("btcusd", "xauusd")

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--version", required=True, help="Exact dukascopy-node npm package version")
    args = parser.parse_args()
    if not shutil.which("npx"):
        raise SystemExit("Install Node.js/npm first.")
    raw = ROOT / "data" / "raw"
    raw.mkdir(parents=True, exist_ok=True)
    for symbol in SYMBOLS:
        if (raw / f"{symbol}.csv").exists() or (raw / f"{symbol}.manifest.json").exists():
            raise SystemExit(f"Refusing to overwrite existing raw file/manifest for {symbol}. Archive it first.")
    with tempfile.TemporaryDirectory() as tmp:
        staged = Path(tmp)
        manifests = {}
        for symbol in SYMBOLS:
            folder = staged / symbol
            folder.mkdir()
            cmd = ["npx", "--yes", f"dukascopy-node@{args.version}", "-i", symbol,
                   "-from", START, "-to", END_EXCLUSIVE, "-t", "d1", "-p", "bid",
                   "-utc", "0", "-f", "csv", "-dir", str(folder), "--retries", "3"]
            subprocess.run(cmd, check=True)
            matches = list(folder.rglob("*.csv"))
            if len(matches) != 1 or matches[0].stat().st_size == 0:
                raise RuntimeError(f"Expected one nonempty CSV for {symbol}; found {matches}")
            dest = staged / f"{symbol}.csv"
            shutil.copyfile(matches[0], dest)
            manifests[symbol] = {
                "instrument": symbol, "provider": "Dukascopy",
                "quote": "bid", "timezone": "UTC", "timeframe": "d1",
                "requested_start": START, "requested_end_exclusive": END_EXCLUSIVE,
                "downloader_version": args.version, "source": "https://www.dukascopy.com/swiss/english/marketwatch/historical/",
                "downloaded_at": datetime.now(timezone.utc).isoformat(),
                "sha256": hashlib.sha256(dest.read_bytes()).hexdigest(),
                "command": cmd, "redistribution_rights": "not verified",
            }
        # Publish only after both commands succeeded.
        for symbol, manifest in manifests.items():
            shutil.copyfile(staged / f"{symbol}.csv", raw / f"{symbol}.csv")
            (raw / f"{symbol}.manifest.json").write_text(json.dumps(manifest, indent=2) + "\n")
    print("Downloads saved. Run prepare_data.py and review the acceptance gate.")

if __name__ == "__main__":
    main()
