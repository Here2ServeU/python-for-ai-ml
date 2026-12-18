from _helpers import ScriptTest, chapter, run

C = chapter(1)


class Chapter01(ScriptTest):
    def test_hello(self):
        out = self.ok(run(C / "01_hello.py"))
        self.assertIn("Hello, world!", out)

    def test_calculator(self):
        out = self.ok(run(C / "02_python_as_a_calculator.py"))
        self.assertEqual(out.split(), ["5", "6", "42", "4.5", "1024", "2", "+", "3", "5"])

    def test_break_it_breaks_on_purpose(self):
        r = run(C / "03_break_it.py")
        self.assertNotEqual(r.returncode, 0)
        self.assertIn("NameError", r.stderr)

    def test_build_hello_ai(self):
        out = self.ok(run(C / "hello_ai.py"))
        for line in ("Total payments: 5000", "Fraud payments: 137", "Honest payments: 4863",
                     "Fraud rate (%): 2.74", "Its accuracy (%): 97.3"):
            self.assertIn(line, out)
