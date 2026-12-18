"""Notice when new data stops looking like the training data (Chapter 14).

A model only knows the world it was trained on. If tomorrow's payments look
different (bigger amounts, more night-time, a new mix of shops), its answers
quietly get worse. That is called DRIFT. Checking for it is cheap; missing it
is expensive.
"""
from __future__ import annotations

import pandas as pd


def _night_share(df: pd.DataFrame) -> float:
    return float(((df["hour"] >= 21) | (df["hour"] < 3)).mean())


def drift_report(reference: pd.DataFrame, current: pd.DataFrame,
                 amount_tolerance: float = 0.25, share_tolerance: float = 0.10) -> dict:
    """Compare a new batch with the training data. Each check says ok: True or False."""
    ref_med, cur_med = float(reference["amount"].median()), float(current["amount"].median())
    amount_change = (cur_med - ref_med) / ref_med

    ref_night, cur_night = _night_share(reference), _night_share(current)

    ref_mix = reference["merchant"].value_counts(normalize=True)
    cur_mix = current["merchant"].value_counts(normalize=True)
    mix_change = float((ref_mix - cur_mix).abs().fillna(1).max())

    checks = {
        "median_amount": {"reference": round(ref_med, 2), "current": round(cur_med, 2),
                          "change_pct": round(amount_change * 100, 1),
                          "ok": abs(amount_change) <= amount_tolerance},
        "night_share": {"reference": round(ref_night, 3), "current": round(cur_night, 3),
                        "ok": abs(cur_night - ref_night) <= share_tolerance},
        "merchant_mix": {"largest_share_change": round(mix_change, 3),
                         "ok": mix_change <= share_tolerance},
    }
    return {"rows": int(len(current)), "drift_detected": not all(c["ok"] for c in checks.values()),
            "checks": checks}
