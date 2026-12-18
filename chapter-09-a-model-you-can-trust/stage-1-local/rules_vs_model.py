"""Chapter 09 extra: did the computer's learned rules beat OUR hand-written rules?

Same data, same fair test (the same 984 hidden rows as train.py).
  * "hand_rules" are the Chapter 06 rules: 2+ warning signs -> fraud
  * "random_forest" is the model train.py builds

For each one we print the CONFUSION MATRIX: the four things a yes/no
prediction can do, plus precision and recall.

Run it from the repo root (inside your .venv box):
    python3 chapter-09-a-model-you-can-trust/stage-1-local/rules_vs_model.py
"""
import argparse
import sys

import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import confusion_matrix, f1_score, precision_score, recall_score
from sklearn.model_selection import train_test_split

parser = argparse.ArgumentParser(description="Hand-written rules vs a learned model.")
parser.add_argument("--input", default="data/transactions.csv")
args = parser.parse_args()

try:
    df = pd.read_csv(args.input)
except FileNotFoundError:
    sys.exit(f"error: {args.input} not found. Are you in the repo root?")

# The same cleaning and the same split as train.py, so the test is identical.
df = df.dropna(subset=["amount"])
X = pd.get_dummies(df[["amount", "hour", "merchant"]], columns=["merchant"])
y = df["is_fraud"]
X_tr, X_te, y_tr, y_te = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)

# 1. Hand-written rules (Chapter 06). They need no training at all.
test_rows = df.loc[X_te.index]
points = ((test_rows["amount"] > 300).astype(int)
          + ((test_rows["hour"] >= 21) | (test_rows["hour"] < 3)).astype(int)
          + test_rows["merchant"].isin(["electronics", "online"]).astype(int))
rules_pred = (points >= 2).astype(int)

# 2. The learned model (same settings as train.py).
forest = RandomForestClassifier(n_estimators=67, max_depth=6, min_samples_leaf=5,
                                class_weight="balanced", random_state=42)
forest.fit(X_tr, y_tr)
forest_pred = forest.predict(X_te)

for name, pred in (("hand_rules", rules_pred), ("random_forest", forest_pred)):
    tn, fp, fn, tp = confusion_matrix(y_te, pred).ravel()
    print(f"{name}")
    print(f"  caught fraud (true positives)    {tp:>4}")
    print(f"  missed fraud (false negatives)   {fn:>4}")
    print(f"  false alarms (false positives)   {fp:>4}")
    print(f"  correctly left alone (true neg.) {tn:>4}")
    print(f"  precision {precision_score(y_te, pred):.3f} · recall {recall_score(y_te, pred):.3f}"
          f" · f1 {f1_score(y_te, pred):.3f}")
