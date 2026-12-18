"""The Chapter 06 hand-written rules, rebuilt as a class (Chapter 11).

A class bundles SETTINGS (here: the limits) with the ACTIONS that use them.
It also gives the rules the same .predict() method a scikit-learn model has,
so the rest of the system can treat "rules" and "model" the same way.
"""
from __future__ import annotations

import pandas as pd


class RuleBasedDetector:
    """Flag a payment when it shows at least `threshold` warning signs."""

    def __init__(self, big_amount: float = 300, threshold: int = 2,
                 risky_merchants: tuple[str, ...] = ("electronics", "online")) -> None:
        self.big_amount = big_amount
        self.threshold = threshold
        self.risky_merchants = risky_merchants

    def points(self, df: pd.DataFrame) -> pd.Series:
        """Warning signs per row (0-3), for every row at once."""
        big = df["amount"].fillna(0) > self.big_amount
        night = (df["hour"] >= 21) | (df["hour"] < 3)
        risky = df["merchant"].isin(self.risky_merchants)
        return big.astype(int) + night.astype(int) + risky.astype(int)

    def predict(self, df: pd.DataFrame) -> pd.Series:
        """1 = flag as fraud, 0 = leave alone."""
        return (self.points(df) >= self.threshold).astype(int)

    def __repr__(self) -> str:
        return f"RuleBasedDetector(big_amount={self.big_amount}, threshold={self.threshold})"
