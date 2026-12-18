from _helpers import ScriptTest, chapter, run

C = chapter(4)


class Chapter04(ScriptTest):
    def test_lessons_run(self):
        for name in ("01_lists.py", "02_for_loops.py", "03_zip_and_comprehensions.py", "04_while_loops.py"):
            with self.subTest(name):
                self.ok(run(C / name))
        self.assertIn("[227.64, 415.22]", self.ok(run(C / "03_zip_and_comprehensions.py")))

    def test_build_scan_payments(self):
        out = self.ok(run(C / "scan_payments.py"))
        self.assertIn("T00004  electronics  2 point(s)  FLAG", out)
        self.assertIn("T00007  electronics  2 point(s)  FLAG", out)
        for line in ("payments checked : 10", "flagged          : 2", "real fraud caught: 1 of 1",
                     "false alarms     : 1", "average amount   : $133.89  (from 9 known amounts)",
                     "biggest amount   : $415.22"):
            self.assertIn(line, out)
