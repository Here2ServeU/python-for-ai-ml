"""Chapter 06 build: the fraud rules, rebuilt as small tested functions.

Same rules as Chapters 03-05, but now each idea has a name, and we can
re-use them. That lets us ask a real AI/ML question:

    "If we change the threshold, how many frauds do we catch,
     and how many honest customers do we annoy?"

Run it from the repo root:
    python3 chapter-06-functions/stage-1-local/fraud_rules.py
"""

ROWS = [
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

RISKY_MERCHANTS = ("electronics", "online")
BIG_AMOUNT = 300


def is_night(hour):
    """True between 9 p.m. and 3 a.m."""
    return hour >= 21 or hour < 3


def is_big(amount):
    """True if the amount is over the limit. A blank (None) amount is not big."""
    return amount is not None and amount > BIG_AMOUNT


def risk_points(txn):
    """Count the warning signs on one payment (0 to 3)."""
    return int(is_big(txn["amount"])) + int(is_night(txn["hour"])) + int(txn["merchant"] in RISKY_MERCHANTS)


def is_flagged(txn, threshold=2):
    """Flag a payment if it has at least `threshold` warning signs."""
    return risk_points(txn) >= threshold


def score_rules(rows, threshold=2):
    """Run the rules on every row and count what happened."""
    flagged = [r for r in rows if is_flagged(r, threshold)]
    caught = sum(r["is_fraud"] for r in flagged)
    return {
        "threshold": threshold,
        "flagged": len(flagged),
        "fraud_caught": caught,
        "fraud_missed": sum(r["is_fraud"] for r in rows) - caught,
        "false_alarms": len(flagged) - caught,
    }


def self_test():
    """Tiny tests: if one fails, we find out NOW, not in front of a customer."""
    assert is_night(2) and is_night(21) and not is_night(3)
    assert is_big(415.22) and not is_big(300) and not is_big(None)
    assert risk_points(ROWS[6]) == 2          # T00007: late night + electronics
    assert is_flagged(ROWS[3]) is True        # T00004: big + electronics
    assert score_rules(ROWS)["flagged"] == 2


def main():
    self_test()
    print("self-test passed")
    print()
    print("threshold  flagged  caught  missed  false_alarms")
    for threshold in (1, 2, 3):
        s = score_rules(ROWS, threshold)
        print(f"{s['threshold']:>9}  {s['flagged']:>7}  {s['fraud_caught']:>6}  "
              f"{s['fraud_missed']:>6}  {s['false_alarms']:>12}")
    print()
    print("Lower threshold: catch more fraud, annoy more honest people.")
    print("Higher threshold: annoy fewer people, miss more fraud.")


# This line means: run main() only when this file is RUN, not when it is IMPORTED.
if __name__ == "__main__":
    main()
