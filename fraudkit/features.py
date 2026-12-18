"""Turn rows into numbers a model can learn from (Chapter 11).

The classic bug this file prevents is called TRAINING/SERVING SKEW.
pd.get_dummies on 5,000 rows makes one column per merchant. On ONE row
(a single live payment) it makes just ONE merchant column, so the model
sees a different shape and breaks or, worse, quietly gives wrong answers.
Fixing the list of merchants up front gives the same columns every time.
"""
from __future__ import annotations

import pandas as pd

from fraudkit.schema import MERCHANTS

FEATURE_COLUMNS: list[str] = ["amount", "hour"] + [f"merchant_{m}" for m in MERCHANTS]


def build_features(df: pd.DataFrame) -> pd.DataFrame:
    """Same columns, same order, whether you pass 5,000 rows or 1."""
    base = df[["amount", "hour", "merchant"]].copy()
    base["merchant"] = pd.Categorical(base["merchant"], categories=MERCHANTS)
    X = pd.get_dummies(base, columns=["merchant"])
    return X[FEATURE_COLUMNS]
