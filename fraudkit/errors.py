"""Our own error types (Chapter 11).

Making a named error for each kind of problem lets the rest of the system
catch exactly that problem, and lets the message say what to do next.
"""


class FraudkitError(Exception):
    """Base class: every error fraudkit raises on purpose is one of these."""


class DataError(FraudkitError):
    """The input data is missing, empty, or the wrong shape."""


class QualityGateError(FraudkitError):
    """A trained model did not beat the bar we set, so we refuse to ship it."""
