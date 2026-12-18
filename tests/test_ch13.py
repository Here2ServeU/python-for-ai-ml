import json
import sys
import tempfile
import unittest

from _helpers import ROOT, ScriptTest, chapter, needs, run

sys.path.insert(0, str(ROOT))
C = chapter(13)


@needs("pandas", "sklearn", "fastapi", "httpx")
class Chapter13(ScriptTest):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        cls.env = {"FRAUDKIT_ARTIFACTS": cls.tmp.name, "FRAUDKIT_LOG_LEVEL": "WARNING"}
        r = run("-m", "fraudkit", "train", env_extra=cls.env)
        assert r.returncode == 0, r.stderr

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def test_save_and_load_lesson(self):
        with tempfile.TemporaryDirectory() as tmp:
            self.assertIn("[0 1]", self.ok(run(C / "01_save_and_load.py", cwd=tmp)))

    def test_model_card(self):
        from pathlib import Path
        card = json.loads((Path(self.tmp.name) / "model_card.json").read_text())
        self.assertEqual(card["metrics"]["random_forest"]["f1"], 0.381)      # same as Chapter 09
        self.assertEqual(card["metrics"]["hand_rules"]["f1"], 0.356)
        self.assertEqual((card["train_rows"], card["test_rows"]), (3933, 984))
        self.assertTrue(card["model_version"].startswith("1.0.0+"))

    def test_predict_command(self):
        risky = json.loads(self.ok(run("-m", "fraudkit", "predict", "--amount", "909.98",
                                       "--merchant", "electronics", "--hour", "1", env_extra=self.env)))
        calm = json.loads(self.ok(run("-m", "fraudkit", "predict", "--amount", "52.12",
                                      "--merchant", "grocery", "--hour", "10", env_extra=self.env)))
        self.assertEqual((risky["fraud_probability"], risky["flagged"]), (0.933, True))
        self.assertEqual((calm["fraud_probability"], calm["flagged"]), (0.013, False))

    def test_predict_without_a_model_fails_clearly(self):
        with tempfile.TemporaryDirectory() as empty:
            r = run("-m", "fraudkit", "predict", "--amount", "5", "--merchant", "fuel", "--hour", "1",
                    env_extra={"FRAUDKIT_ARTIFACTS": empty})
        self.assertIn("Train one first", r.stderr)
        self.assertNotIn("Traceback", r.stderr)

    def test_api(self):
        from fastapi.testclient import TestClient

        from fraudkit.api import create_app
        from fraudkit.config import Settings
        client = TestClient(create_app(Settings.from_env({"FRAUDKIT_ARTIFACTS": self.tmp.name})))

        self.assertEqual(client.get("/health").json()["status"], "ok")
        r = client.post("/predict", json={"txn_id": "T00098", "amount": 909.98, "merchant": "electronics", "hour": 1})
        self.assertEqual(r.status_code, 200)
        self.assertEqual((r.json()["txn_id"], r.json()["flagged"]), ("T00098", True))
        for bad in ({"amount": -5, "merchant": "fuel", "hour": 1},
                    {"amount": 5, "merchant": "casino", "hour": 1},
                    {"amount": 5, "merchant": "fuel", "hour": 24},
                    {"merchant": "fuel", "hour": 1}):
            with self.subTest(bad=bad):
                self.assertEqual(client.post("/predict", json=bad).status_code, 422)


if __name__ == "__main__":
    unittest.main()
