"""Load, check and clean the transactions CSV (Chapter 11).

Every function here takes plain inputs and returns a result: no printing,
no exiting. The command line (__main__.py) decides what to show the user.
That split is what lets us test these functions (Chapter 12).
"""
from __future__ import annotations

import hashlib
import logging
from pathlib import Path

import pandas as pd

from fraudkit.errors import DataError
from fraudkit.schema import COLUMNS, MERCHANTS

log = logging.getLogger(__name__)


def load_transactions(path: str | Path) -> pd.DataFrame:
    """Read the CSV and check it has the shape we expect. Raise DataError if not."""
    path = Path(path)
    if not path.exists():
        raise DataError(f"{path} not found. Are you in the repo root?")
    df = pd.read_csv(path)
    if df.empty:
        raise DataError(f"{path} has no data rows")
    missing = set(COLUMNS) - set(df.columns)
    if missing:
        raise DataError(f"{path} is missing column(s): {', '.join(sorted(missing))}")
    unknown = set(df["merchant"]) - set(MERCHANTS)
    if unknown:
        raise DataError(f"{path} has unknown merchant(s): {', '.join(sorted(unknown))}")
    log.info("loaded %d rows from %s", len(df), path)
    return df


def clean(df: pd.DataFrame) -> pd.DataFrame:
    """Drop rows with a blank amount. Return a NEW table; never change the input."""
    out = df.dropna(subset=["amount"]).copy()
    out["amount"] = pd.to_numeric(out["amount"])
    log.info("cleaned: %d -> %d rows (dropped blank amounts)", len(df), len(out))
    return out


def summarize(df: pd.DataFrame) -> dict:
    """The same numbers as Chapters 07 and 08: a check that nothing drifted."""
    rate = float(df["is_fraud"].mean())
    return {
        "rows": int(len(df)),
        "missing_amount": int(df["amount"].isna().sum()),
        "fraud_rows": int(df["is_fraud"].sum()),
        "fraud_rate_pct": round(rate * 100, 2),
        "fraud_rate_by_merchant_pct": (df.groupby("merchant")["is_fraud"].mean() * 100).round(1).to_dict(),
    }


def fingerprint(path: str | Path) -> str:
    """A short ID for the exact bytes of a file. Same file -> same ID, every time."""
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()[:12]
