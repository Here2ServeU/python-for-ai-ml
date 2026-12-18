"""Chapter 04 build: run the Chapter 03 rules on TEN payments with a loop.

These are the first 10 rows of data/transactions.csv, stored as lists:
item 0 of every list is row 1, item 1 is row 2, and so on.

Run it from the repo root:
    python3 chapter-04-lists-and-loops/stage-1-local/scan_payments.py
"""

txn_ids   = ["T00001", "T00002", "T00003", "T00004", "T00005",
             "T00006", "T00007", "T00008", "T00009", "T00010"]
amounts   = [68.97, 227.64, 52.12, 415.22, 129.45, 93.78, None, 62.79, 77.85, 77.23]
merchants = ["online", "electronics", "grocery", "electronics", "fuel",
             "fuel", "electronics", "grocery", "grocery", "grocery"]
hours     = [12, 17, 10, 9, 14, 10, 2, 14, 4, 19]
is_fraud  = [0, 0, 0, 0, 0, 0, 1, 0, 0, 0]    # the real answers (1 = fraud)

flags = 0
caught = 0
false_alarms = 0

for txn_id, amount, merchant, hour, fraud in zip(txn_ids, amounts, merchants, hours, is_fraud):
    points = 0
    if amount is not None and amount > 300:
        points = points + 1
    if hour >= 21 or hour < 3:
        points = points + 1
    if merchant in ("electronics", "online"):
        points = points + 1

    flagged = points >= 2
    if flagged:
        flags = flags + 1
        if fraud == 1:
            caught = caught + 1
        else:
            false_alarms = false_alarms + 1

    print(f"{txn_id}  {merchant:<12} {points} point(s)  {'FLAG' if flagged else 'ok'}")

known = [a for a in amounts if a is not None]          # skip the blank amount
print()
print(f"payments checked : {len(txn_ids)}")
print(f"flagged          : {flags}")
print(f"real fraud caught: {caught} of {sum(is_fraud)}")
print(f"false alarms     : {false_alarms}")
print(f"average amount   : ${sum(known) / len(known):.2f}  (from {len(known)} known amounts)")
print(f"biggest amount   : ${max(known):.2f}")
