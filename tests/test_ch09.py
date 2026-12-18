"""Chapter 09: a model you can trust. These are the numbers from Module 2 in the videos."""
import json
import tempfile
from pathlib import Path

from _helpers import DATA, ScriptTest, chapter, needs, run

C = chapter(9)


@needs("pandas", "sklearn")
class Chapter09(ScriptTest):
    def test_build_train(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = self.ok(run(C / "train.py", "--input", DATA, "--out", "metrics.json", cwd=tmp))
            m = json.loads((Path(tmp) / "metrics.json").read_text())
        self.assertIn("loaded 5000 rows; 83 missing amounts", out)
        self.assertIn("3933 train rows · 984 test rows", out)
        self.assertEqual((m["test_rows"], m["fraud_in_test"]), (984, 27))
        self.assertEqual(m["models"], {
            "always_not_fraud": {"accuracy": 0.973, "f1": 0.0},
            "logistic_regression": {"accuracy": 0.887, "f1": 0.302},
            "random_forest": {"accuracy": 0.921, "f1": 0.381},
        })

    def test_rules_vs_model(self):
        out = self.ok(run(C / "rules_vs_model.py", "--input", DATA))
        self.assertIn("precision 0.243 · recall 0.667 · f1 0.356", out)   # hand rules
        self.assertIn("precision 0.242 · recall 0.889 · f1 0.381", out)   # random forest
