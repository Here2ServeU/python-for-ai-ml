# Lesson 3 · unittest: Python's built-in testing tool. Tests are code that checks code.
#
#     python3 chapter-12-code-that-stays-working/stage-1-local/03_unittest_basics.py
import unittest


def is_night(hour: int) -> bool:
    return hour >= 21 or hour < 3


class IsNightTest(unittest.TestCase):       # a group of tests
    def test_late_evening_is_night(self):   # every test name starts with test_
        self.assertTrue(is_night(23))

    def test_three_am_is_day(self):         # the EDGE: where bugs hide
        self.assertFalse(is_night(3))

    def test_every_hour_gives_a_bool(self):
        for hour in range(24):
            with self.subTest(hour=hour):   # if one hour fails, it tells you which
                self.assertIsInstance(is_night(hour), bool)


if __name__ == "__main__":
    unittest.main(verbosity=2)
