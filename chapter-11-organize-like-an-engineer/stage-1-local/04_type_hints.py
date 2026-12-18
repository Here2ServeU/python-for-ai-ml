# Lesson 4 · Type hints: write down what goes IN and what comes OUT.
# Python does not enforce them, but your editor and tools (like mypy) read them,
# and so do the humans who use your code next year.
#
#     python3 chapter-11-organize-like-an-engineer/stage-1-local/04_type_hints.py


def fraud_rate(labels: list[int]) -> float:
    """Share of 1s in a list of 0/1 labels."""
    return sum(labels) / len(labels)


def describe(amount: float | None, merchant: str = "unknown") -> str:
    if amount is None:
        return f"blank amount at {merchant}"
    return f"${amount:.2f} at {merchant}"


print(fraud_rate([0, 0, 1, 0]))          # 0.25
print(describe(415.22, "electronics"))
print(describe(None))
print(fraud_rate.__annotations__)        # the hints are stored, so tools can read them
