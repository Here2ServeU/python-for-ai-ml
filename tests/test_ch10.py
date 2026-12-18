"""Chapter 10: make it explain itself. These are the numbers from Module 3 in the videos."""
import json
import tempfile
from pathlib import Path

from _helpers import ScriptTest, chapter, run

EXPLAIN = chapter(10) / "explain.py"
METRICS = {"test_rows": 984, "fraud_in_test": 27, "models": {
    "always_not_fraud": {"accuracy": 0.973, "f1": 0.0},
    "logistic_regression": {"accuracy": 0.887, "f1": 0.302},
    "random_forest": {"accuracy": 0.921, "f1": 0.381}}}


class Chapter10(ScriptTest):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.dir = Path(self.tmp.name)
        (self.dir / "metrics.json").write_text(json.dumps(METRICS))   # Chapter 09's output

    def tearDown(self):
        self.tmp.cleanup()

    def test_build_explain_offline(self):
        cases = [
            ([], "input_tokens=88 output_tokens=77 · cost $0.00142"),
            (["--input-rate", "1.00", "--output-rate", "5.00"], "input_tokens=88 output_tokens=77 · cost $0.00047"),
            (["--max-tokens", "60"], "input_tokens=88 output_tokens=60 · cost $0.00116"),
        ]
        for extra, expected in cases:
            with self.subTest(extra=extra):
                self.assertIn(expected, self.ok(run(EXPLAIN, "--offline", *extra, cwd=self.dir)))
        self.assertTrue((self.dir / "summary.md").exists())

    def test_no_key_fails_loudly(self):
        r = run(EXPLAIN, cwd=self.dir, drop_env=("ANTHROPIC_API_KEY",))
        self.assertNotEqual(r.returncode, 0)
        self.assertIn("ANTHROPIC_API_KEY is not set", r.stderr)

    def test_no_metrics_fails_loudly(self):
        (self.dir / "metrics.json").unlink()
        r = run(EXPLAIN, "--offline", cwd=self.dir)
        self.assertIn("Run Chapter 09 first", r.stderr)
        self.assertNotIn("Traceback", r.stderr)
