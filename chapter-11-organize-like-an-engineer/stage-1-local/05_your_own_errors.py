# Lesson 5 · Your own error types: name each problem so callers can catch it.
#
#     python3 chapter-11-organize-like-an-engineer/stage-1-local/05_your_own_errors.py


class DataError(Exception):          # a new error type, built from Python's Exception
    """The data is missing or the wrong shape."""


def check_columns(columns: list[str]) -> None:
    needed = {"amount", "merchant", "hour", "is_fraud"}
    missing = needed - set(columns)          # set math: what is needed but not there?
    if missing:
        raise DataError(f"missing column(s): {', '.join(sorted(missing))}")


try:
    check_columns(["amount", "merchant"])
except DataError as err:
    print("caught it:", err)

# The RULE in fraudkit: inside the package we RAISE errors. Only the command line
# (fraudkit/__main__.py) CATCHES them and prints one clear sentence for the user.
