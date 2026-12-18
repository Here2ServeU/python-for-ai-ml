"""Chapter 07: files, errors and the box. These are the numbers from Module 1 in the videos."""
import json
import tempfile
import unittest
from pathlib import Path

from _helpers import DATA, ROOT, ScriptTest, chapter, run

INSPECT = chapter(7) / "inspect_data.py"


class Chapter07(ScriptTest):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        cls.dir = Path(cls.tmp.name)

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def test_dataset_rebuilds_exactly(self):
        out = self.dir / "rebuilt.csv"
        self.ok(run(ROOT / "data" / "make_data.py", "--out", out, cwd=self.dir))
        self.assertEqual(out.read_text(), DATA.read_text())

    def test_build_inspect(self):
        self.ok(run(INSPECT, "--input", DATA, "--out", "summary.json", cwd=self.dir))
        s = json.loads((self.dir / "summary.json").read_text())
        self.assertEqual((s["rows"], s["missing_amount"], s["fraud_rows"], s["fraud_rate_pct"]), (5000, 83, 137, 2.74))
        self.assertEqual(s["fraud_rate_by_merchant_pct"],
                         {"electronics": 4.6, "fuel": 2.1, "grocery": 2.1, "online": 3.2, "travel": 1.7})
        self.assertEqual(s["always_not_fraud_accuracy_pct"], 97.3)

    def test_missing_file_fails_loudly(self):
        r = run(INSPECT, "--input", "data/missing.csv", cwd=self.dir)
        self.assertNotEqual(r.returncode, 0)
        self.assertIn("error: data/missing.csv not found. Are you in the repo root?", r.stderr)
        self.assertNotIn("Traceback", r.stderr)

    def test_missing_column_fails_loudly(self):
        bad = self.dir / "bad.csv"
        bad.write_text("txn_id,amount\nT1,5\n")
        r = run(INSPECT, "--input", bad, cwd=self.dir)
        self.assertIn("missing column(s): hour, is_fraud, merchant", r.stderr)
        self.assertNotIn("Traceback", r.stderr)


if __name__ == "__main__":
    unittest.main()
