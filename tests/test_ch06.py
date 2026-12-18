import importlib.util

from _helpers import ScriptTest, chapter, run

C = chapter(6)


def load_fraud_rules():
    """Import fraud_rules.py as a module, so we can test its functions directly."""
    spec = importlib.util.spec_from_file_location("fraud_rules", C / "fraud_rules.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class Chapter06(ScriptTest):
    def test_lessons_run(self):
        for name in ("01_def_and_return.py", "02_parameters_and_defaults.py", "03_scope.py", "04_tiny_tests.py"):
            with self.subTest(name):
                self.ok(run(C / name))

    def test_build_threshold_table(self):
        out = self.ok(run(C / "fraud_rules.py"))
        self.assertIn("self-test passed", out)
        rows = [line.split() for line in out.splitlines() if line.strip()[:1].isdigit()]
        self.assertEqual(rows, [["1", "4", "1", "0", "3"], ["2", "2", "1", "0", "1"], ["3", "0", "0", "1", "0"]])

    def test_functions_directly(self):
        fr = load_fraud_rules()
        self.assertTrue(fr.is_night(0))
        self.assertFalse(fr.is_night(3))
        self.assertFalse(fr.is_big(None))
        self.assertEqual(fr.risk_points({"amount": 999, "hour": 23, "merchant": "online"}), 3)
        self.assertEqual(fr.score_rules(fr.ROWS, 1)["false_alarms"], 3)
