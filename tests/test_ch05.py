import json

from _helpers import ScriptTest, chapter, run

C = chapter(5)


class Chapter05(ScriptTest):
    def test_lessons_run(self):
        for name in ("01_dictionaries.py", "02_list_of_dicts.py", "03_json.py"):
            with self.subTest(name):
                self.ok(run(C / name))
        self.assertIn("{'electronics': 2, 'grocery': 1}", self.ok(run(C / "02_list_of_dicts.py")))

    def test_build_merchant_report_is_valid_json(self):
        report = json.loads(self.ok(run(C / "merchant_report.py")))
        self.assertEqual(report["rows"], 10)
        self.assertEqual(report["fraud_rows"], 1)
        self.assertEqual(list(report["by_merchant"]), ["electronics", "fuel", "grocery", "online"])
        self.assertEqual(report["by_merchant"]["electronics"],
                         {"payments": 3, "fraud": 1, "total_amount": 642.86, "missing_amount": 1})
        self.assertEqual(report["by_merchant"]["grocery"]["total_amount"], 269.99)
