import json

from _helpers import ScriptTest, chapter, needs, run

C = chapter(11)


class Chapter11Lessons(ScriptTest):
    def test_lessons_run(self):
        for name in ("01_modules.py", "02_classes.py", "03_dataclasses.py", "04_type_hints.py", "05_your_own_errors.py"):
            with self.subTest(name):
                self.ok(run(C / name))
        self.assertIn("refused: hour must be 0-23, got 30", self.ok(run(C / "03_dataclasses.py")))


@needs("pandas", "sklearn")
class Chapter11Fraudkit(ScriptTest):
    def test_build_inspect_command(self):
        s = json.loads(self.ok(run("-m", "fraudkit", "inspect", "--log-level", "WARNING")))
        self.assertEqual((s["rows"], s["missing_amount"], s["fraud_rows"], s["fraud_rate_pct"]), (5000, 83, 137, 2.74))

    def test_build_rules_command(self):
        out = self.ok(run("-m", "fraudkit", "rules", "--log-level", "WARNING"))
        self.assertIn("RuleBasedDetector(big_amount=300, threshold=2)", out)
        self.assertEqual(json.loads(out.split("\n", 1)[1])["f1"], 0.3)

    def test_bad_data_fails_with_one_clear_line(self):
        r = run("-m", "fraudkit", "inspect", env_extra={"FRAUDKIT_DATA": "data/nope.csv"})
        self.assertNotEqual(r.returncode, 0)
        self.assertIn("nope.csv not found", r.stderr)
        self.assertNotIn("Traceback", r.stderr)
