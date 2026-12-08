"""Synthetic fixtures only: test mechanics, never estimate market performance."""
import csv
import importlib.util
import tempfile
import unittest
from datetime import date
from pathlib import Path

spec = importlib.util.spec_from_file_location("prepare_data", Path(__file__).resolve().parents[1] / "src/Python/prepare_data.py")
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)

class PreparationTests(unittest.TestCase):
    def run_rows(self, rows):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "fixture.csv"
            with path.open("w", newline="") as f:
                w = csv.writer(f)
                w.writerow(["timestamp", "open", "high", "low", "close"])
                w.writerows(rows)
            return module.prepare(path, date(2024,12,30), date(2025,1,2))

    def test_returns_and_split(self):
        rows, report = self.run_rows([
            ["2025-01-02T00:00:00Z", 100, 112, 99, 110],
            ["2024-12-30T00:00:00Z", 99, 101, 98, 100],
        ])
        self.assertEqual(rows[0]["log_return"], "")
        self.assertAlmostEqual(rows[1]["log_return"], __import__("math").log(1.1))
        self.assertEqual(rows[1]["split"], "validation")
        self.assertEqual(report["rows"], 2)

    def test_duplicate_rejected(self):
        row = ["2024-12-30", 99, 101, 98, 100]
        with self.assertRaisesRegex(ValueError, "duplicate"):
            self.run_rows([row, row])

    def test_bad_ohlc_rejected(self):
        with self.assertRaisesRegex(ValueError, "inconsistent"):
            self.run_rows([["2024-12-30", 100, 99, 98, 100]])

    def test_epoch_milliseconds(self):
        self.assertEqual(str(module.parse_timestamp("1704067200000").date()), "2024-01-01")

if __name__ == "__main__":
    unittest.main()
