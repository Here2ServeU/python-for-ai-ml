import json
import tempfile
from pathlib import Path

from _helpers import DATA, ScriptTest, chapter, needs, run

C = chapter(8)


@needs("pandas", "numpy")
class Chapter08(ScriptTest):
    def test_lessons_run(self):
        for name in ("01_numpy_arrays.py", "02_pandas_dataframe.py", "03_filter_group_clean.py"):
            with self.subTest(name):
                self.ok(run(C / name))

    def test_build_profile_matches_chapter_07(self):
        with tempfile.TemporaryDirectory() as tmp:
            self.ok(run(C / "explore_data.py", "--input", DATA, "--out", "profile.json", cwd=tmp))
            p = json.loads((Path(tmp) / "profile.json").read_text())
        self.assertEqual((p["rows"], p["missing_amount"], p["fraud_rows"], p["fraud_rate_pct"]), (5000, 83, 137, 2.74))
        self.assertEqual(p["fraud_rate_by_merchant_pct"],
                         {"electronics": 4.6, "fuel": 2.1, "grocery": 2.1, "online": 3.2, "travel": 1.7})
        self.assertEqual(p["median_amount"], {"fraud": 294.39, "not_fraud": 85.55})
        self.assertEqual(p["night_share_pct"], {"fraud": 73.7, "not_fraud": 6.1})
