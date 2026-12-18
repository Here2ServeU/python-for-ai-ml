from _helpers import ScriptTest, chapter, run

C = chapter(2)


class Chapter02(ScriptTest):
    def test_lessons_run(self):
        for name in ("01_variables.py", "02_types.py", "03_fstrings.py"):
            with self.subTest(name):
                self.ok(run(C / name))

    def test_types(self):
        out = self.ok(run(C / "02_types.py"))
        for t in ("int", "float", "str", "bool", "NoneType"):
            self.assertIn(f"<class '{t}'>", out)
        self.assertIn("23", out)

    def test_build_transaction_card(self):
        out = self.ok(run(C / "transaction_card.py"))
        for line in ("amount        $415.22  (float)", "hour          9  (int)",
                     "is fraud?     False  (bool)", "in cents      41522", "2% fee        $8.30",
                     "big amount?   True", "late night?   False"):
            self.assertIn(line, out)
