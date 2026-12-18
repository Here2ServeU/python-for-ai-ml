"""Chapter 08 build: profile the dataset with pandas and NumPy.

Chapter 07 counted rows, blanks and fraud with about 40 lines of plain Python.
Here pandas does the same in a few lines, and it MUST get the same answers:
if two methods disagree, one of them has a bug.

Then we look for PATTERNS a model could learn: are fraud payments bigger?
Do they happen at night? That is called exploring the data, and it always
comes before training a model.

Run it from the repo root (inside your .venv box):
    python3 chapter-08-pandas-and-numpy/stage-1-local/explore_data.py
    python3 chapter-08-pandas-and-numpy/stage-1-local/explore_data.py --input data/transactions.csv --out profile.json
"""
import argparse
import json
import sys

import numpy as np
import pandas as pd


def load(path):
    try:
        return pd.read_csv(path)
    except FileNotFoundError:
        sys.exit(f"error: {path} not found. Are you in the repo root?")


def profile(df):
    is_night = (df["hour"] >= 21) | (df["hour"] < 3)          # | means "or", on every row at once
    fraud = df["is_fraud"] == 1
    return {
        # 1. The same checks as Chapter 07
        "rows": int(len(df)),
        "missing_amount": int(df["amount"].isna().sum()),
        "fraud_rows": int(fraud.sum()),
        "fraud_rate_pct": round(float(fraud.mean() * 100), 2),
        "fraud_rate_by_merchant_pct": (df.groupby("merchant")["is_fraud"].mean() * 100).round(1).to_dict(),
        # 2. New: patterns a model could learn
        "median_amount": {
            "fraud": round(float(df.loc[fraud, "amount"].median()), 2),
            "not_fraud": round(float(df.loc[~fraud, "amount"].median()), 2),   # ~ means "not"
        },
        "night_share_pct": {
            "fraud": round(float(is_night[fraud].mean() * 100), 1),
            "not_fraud": round(float(is_night[~fraud].mean() * 100), 1),
        },
        # 3. NumPy: a log squashes huge amounts, so a model is not dazzled by them
        "log_amount_range": [round(float(v), 2) for v in np.log1p(df["amount"].dropna()).agg(["min", "max"])],
    }


def main():
    parser = argparse.ArgumentParser(description="Profile the course dataset with pandas.")
    parser.add_argument("--input", default="data/transactions.csv")
    parser.add_argument("--out", default="profile.json")
    args = parser.parse_args()

    p = profile(load(args.input))
    for key, value in p.items():
        print(f"{key:<27}{value}")
    with open(args.out, "w") as f:
        json.dump(p, f, indent=2)
    print(f"saved -> {args.out}")


if __name__ == "__main__":
    main()
