from _helpers import ScriptTest, chapter, run

C = chapter(3)


class Chapter03(ScriptTest):
    def test_lessons_run(self):
        self.assertEqual(self.ok(run(C / "01_comparisons.py")).split(), ["True", "False", "True", "True", "True"])
        self.assertIn("big purchase", self.ok(run(C / "02_if_elif_else.py")))
        self.assertEqual(self.ok(run(C / "03_and_or_not.py")).split(), ["True", "True", "True", "False", "True"])

    def test_build_rule_checker(self):
        out = self.ok(run(C / "rule_checker.py"))
        self.assertIn("T00007: 2 point(s) -> FLAG", out)
        self.assertIn("amount-unknown late-night risky-shop", out)
