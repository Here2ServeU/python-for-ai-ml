"""Chapter 12 build: unit tests for the fraudkit package.

A unit test checks ONE small piece (a "unit") on its own: fast, exact, no network.
Read these as examples, then add your own (see the chapter's exercises).
"""
import sys
import unittest

from _helpers import ROOT, ScriptTest, chapter, has, needs, run

sys.path.insert(0, str(ROOT))          # so "import fraudkit" works from the tests folder

C = chapter(12)


class Chapter12Lessons(ScriptTest):
    def test_lessons_run(self):
        for name in ("01_logging.py", "02_settings_from_env.py", "03_unittest_basics.py", "04_test_the_unhappy_path.py"):
            with self.subTest(name):
                self.ok(run(C / name))

    def test_settings_come_from_the_environment(self):
        out = self.ok(run(C / "02_settings_from_env.py", env_extra={"FRAUD_THRESHOLD": "0.8"}))
        self.assertIn("threshold = 0.8", out)


class SchemaTest(unittest.TestCase):
    def setUp(self):
        if not has("pandas"):
            self.skipTest("needs pandas: build your .venv box first (Chapter 07)")
        from fraudkit.schema import Transaction
        self.Transaction = Transaction

    def test_from_dict_converts_text(self):
        t = self.Transaction.from_dict({"txn_id": "T1", "amount": "415.22", "merchant": "fuel", "hour": "9"})
        self.assertEqual((t.amount, t.hour), (415.22, 9))

    def test_blank_amount_is_none(self):
        self.assertIsNone(self.Transaction.from_dict({"amount": "", "merchant": "fuel", "hour": "2"}).amount)

    def test_bad_values_are_refused(self):
        from fraudkit.errors import DataError
        for bad in ({"amount": 5, "merchant": "casino", "hour": 1},
                    {"amount": 5, "merchant": "fuel", "hour": 24},
                    {"amount": -1, "merchant": "fuel", "hour": 1}):
            with self.subTest(bad=bad), self.assertRaises(DataError):
                self.Transaction(**bad)


@needs("pandas")
class FeaturesTest(unittest.TestCase):
    def test_one_row_gets_every_column(self):
        """The training/serving skew bug: one row must give the same columns as 5,000."""
        import pandas as pd

        from fraudkit.features import FEATURE_COLUMNS, build_features
        X = build_features(pd.DataFrame([{"amount": 10.0, "hour": 1, "merchant": "fuel"}]))
        self.assertEqual(list(X.columns), FEATURE_COLUMNS)
        self.assertEqual(int(X.loc[0, "merchant_fuel"]), 1)
        self.assertEqual(int(X.loc[0, "merchant_travel"]), 0)


@needs("pandas")
class RulesTest(unittest.TestCase):
    def test_matches_chapter_06(self):
        import pandas as pd

        from fraudkit.rules import RuleBasedDetector
        df = pd.DataFrame([
            {"amount": 415.22, "hour": 9, "merchant": "electronics"},   # T00004: FLAG
            {"amount": None, "hour": 2, "merchant": "electronics"},     # T00007: FLAG
            {"amount": 52.12, "hour": 10, "merchant": "grocery"},       # T00003: ok
        ])
        self.assertEqual(RuleBasedDetector().predict(df).tolist(), [1, 1, 0])
        self.assertEqual(RuleBasedDetector(threshold=3).predict(df).tolist(), [0, 0, 0])


@needs("pandas")
class DataTest(unittest.TestCase):
    def test_summary_numbers(self):
        from fraudkit.data import load_transactions, summarize
        s = summarize(load_transactions(ROOT / "data" / "transactions.csv"))
        self.assertEqual((s["rows"], s["missing_amount"], s["fraud_rows"]), (5000, 83, 137))

    def test_clean_does_not_change_its_input(self):
        from fraudkit.data import clean, load_transactions
        raw = load_transactions(ROOT / "data" / "transactions.csv")
        cleaned = clean(raw)
        self.assertEqual((len(raw), len(cleaned)), (5000, 4917))

    def test_missing_file_raises_data_error(self):
        from fraudkit.data import load_transactions
        from fraudkit.errors import DataError
        with self.assertRaisesRegex(DataError, "not found"):
            load_transactions("no/such/file.csv")


@needs("pandas")
class ConfigTest(unittest.TestCase):
    def test_defaults(self):
        from fraudkit.config import Settings
        s = Settings.from_env({})
        self.assertEqual((s.threshold, s.min_f1, s.log_level), (0.5, 0.30, "INFO"))

    def test_environment_wins(self):
        from fraudkit.config import Settings
        s = Settings.from_env({"FRAUDKIT_THRESHOLD": "0.7", "FRAUDKIT_LOG_LEVEL": "debug"})
        self.assertEqual((s.threshold, s.log_level), (0.7, "DEBUG"))

    def test_bad_settings_fail_clearly(self):
        from fraudkit.config import Settings
        from fraudkit.errors import FraudkitError
        for env in ({"FRAUDKIT_THRESHOLD": "high"}, {"FRAUDKIT_THRESHOLD": "1.5"}):
            with self.subTest(env=env), self.assertRaises(FraudkitError):
                Settings.from_env(env)


@needs("pandas", "sklearn")
class QualityGateTest(unittest.TestCase):
    def test_gate(self):
        from fraudkit.pipeline import quality_gate
        good = {"always_not_fraud": {"f1": 0.0}, "hand_rules": {"f1": 0.356}, "random_forest": {"f1": 0.381}}
        bad = {"always_not_fraud": {"f1": 0.0}, "hand_rules": {"f1": 0.356}, "random_forest": {"f1": 0.30}}
        self.assertEqual(quality_gate(good, 0.30), [])
        self.assertEqual(len(quality_gate(bad, 0.35)), 2)     # loses to the rules AND below the bar


if __name__ == "__main__":
    unittest.main()
