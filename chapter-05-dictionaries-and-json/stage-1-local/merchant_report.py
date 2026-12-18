"""Chapter 05 build: a merchant report, as JSON.

The same 10 payments as Chapter 04, now stored the professional way:
a list of dicts, one dict per row. We group them by merchant and print
the report as JSON, the format AI services and web APIs use.

Run it from the repo root:
    python3 chapter-05-dictionaries-and-json/stage-1-local/merchant_report.py
"""
import json

rows = [
    {"txn_id": "T00001", "amount": 68.97,  "merchant": "online",      "hour": 12, "is_fraud": 0},
    {"txn_id": "T00002", "amount": 227.64, "merchant": "electronics", "hour": 17, "is_fraud": 0},
    {"txn_id": "T00003", "amount": 52.12,  "merchant": "grocery",     "hour": 10, "is_fraud": 0},
    {"txn_id": "T00004", "amount": 415.22, "merchant": "electronics", "hour": 9,  "is_fraud": 0},
    {"txn_id": "T00005", "amount": 129.45, "merchant": "fuel",        "hour": 14, "is_fraud": 0},
    {"txn_id": "T00006", "amount": 93.78,  "merchant": "fuel",        "hour": 10, "is_fraud": 0},
    {"txn_id": "T00007", "amount": None,   "merchant": "electronics", "hour": 2,  "is_fraud": 1},
    {"txn_id": "T00008", "amount": 62.79,  "merchant": "grocery",     "hour": 14, "is_fraud": 0},
    {"txn_id": "T00009", "amount": 77.85,  "merchant": "grocery",     "hour": 4,  "is_fraud": 0},
    {"txn_id": "T00010", "amount": 77.23,  "merchant": "grocery",     "hour": 19, "is_fraud": 0},
]

# One dict per merchant, holding a few running totals: a dict of dicts.
report = {}
for r in rows:
    m = r["merchant"]
    if m not in report:
        report[m] = {"payments": 0, "fraud": 0, "total_amount": 0.0, "missing_amount": 0}
    report[m]["payments"] += 1                  # += 1 is short for: x = x + 1
    report[m]["fraud"] += r["is_fraud"]
    if r["amount"] is None:
        report[m]["missing_amount"] += 1
    else:
        report[m]["total_amount"] += r["amount"]

for m in report:                                # tidy the money to 2 decimal places
    report[m]["total_amount"] = round(report[m]["total_amount"], 2)

summary = {
    "rows": len(rows),
    "fraud_rows": sum(r["is_fraud"] for r in rows),
    "by_merchant": dict(sorted(report.items())),   # sorted A to Z, so it is easy to read
}
print(json.dumps(summary, indent=2))
