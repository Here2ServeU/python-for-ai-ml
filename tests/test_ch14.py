import json
import tempfile
from pathlib import Path

from _helpers import ScriptTest, chapter, needs, run

C = chapter(14)


@needs("pandas", "sklearn", "fastapi", "httpx")
class Chapter14(ScriptTest):
    def test_build_ship(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = self.ok(run("-m", "fraudkit", "ship", env_extra={"FRAUDKIT_ARTIFACTS": tmp, "FRAUDKIT_LOG_LEVEL": "WARNING"}))
            report = json.loads((Path(tmp) / "ship_report.json").read_text())
        self.assertIn("drift detected: False", out)
        self.assertTrue(report["shipped"])
        self.assertTrue(report["smoke_test"]["ok"])
        self.assertFalse(report["drift"]["drift_detected"])
        self.assertEqual(report["metrics"]["random_forest"]["f1"], 0.381)

    def test_quality_gate_blocks_a_weak_model(self):
        with tempfile.TemporaryDirectory() as tmp:
            r = run("-m", "fraudkit", "ship", env_extra={"FRAUDKIT_ARTIFACTS": tmp, "FRAUDKIT_MIN_F1": "0.9"})
            self.assertNotEqual(r.returncode, 0)
            self.assertIn("model NOT saved", r.stderr)
            self.assertFalse((Path(tmp) / "model.joblib").exists())     # nothing weak was saved

    def test_drift_alarm(self):
        out = self.ok(run(C / "01_simulate_drift.py"))
        self.assertIn("same kind of data : false", out)
        self.assertIn("next month        : true", out)

    def test_retry_lesson(self):
        self.assertIn("scored!", self.ok(run(C / "02_retry_with_backoff.py")))
