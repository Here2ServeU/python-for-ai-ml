# Lesson 1 · Watch the drift alarm go off.
# We fake "next month's" payments: prices up 60%, and 1 in 5 payments now happens late at night.
# The model was never trained on that world. The drift check should notice.
#
#     python3 chapter-14-ship-the-system/stage-1-local/01_simulate_drift.py
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))   # let this file import fraudkit from the repo root

from fraudkit.data import clean, load_transactions             # noqa: E402  (import after the line above, on purpose)
from fraudkit.monitor import drift_report                      # noqa: E402

data = clean(load_transactions("data/transactions.csv"))
today = data.sample(1000, random_state=1)

next_month = today.copy()
next_month["amount"] = next_month["amount"] * 1.6                     # prices up 60%
late = next_month.sample(frac=0.20, random_state=2).index
next_month.loc[late, "hour"] = 23                                     # 20% of payments move to 11 p.m.

print("same kind of data :", json.dumps(drift_report(data, today)["drift_detected"]))
report = drift_report(data, next_month)
print("next month        :", json.dumps(report["drift_detected"]))
for name, check in report["checks"].items():
    print(f"  {name:<14} ok={check['ok']}  {check}")
