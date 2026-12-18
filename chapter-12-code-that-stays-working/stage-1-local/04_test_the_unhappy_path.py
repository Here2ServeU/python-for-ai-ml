# Lesson 4 · Test the unhappy path: bad input must fail LOUDLY and CLEARLY.
#
#     python3 chapter-12-code-that-stays-working/stage-1-local/04_test_the_unhappy_path.py
import unittest


def parse_amount(text: str) -> float | None:
    """'415.22' -> 415.22, '' -> None, 'abc' -> ValueError with a clear message."""
    if text.strip() == "":
        return None
    try:
        value = float(text)
    except ValueError:
        raise ValueError(f"amount {text!r} is not a number") from None
    if value <= 0:
        raise ValueError(f"amount must be positive, got {value}")
    return value


class ParseAmountTest(unittest.TestCase):
    def test_good(self):
        self.assertEqual(parse_amount("415.22"), 415.22)

    def test_blank_is_none_not_zero(self):
        self.assertIsNone(parse_amount(""))

    def test_text_fails_clearly(self):
        with self.assertRaisesRegex(ValueError, "is not a number"):
            parse_amount("abc")

    def test_negative_fails(self):
        with self.assertRaises(ValueError):
            parse_amount("-5")


if __name__ == "__main__":
    unittest.main(verbosity=2)
