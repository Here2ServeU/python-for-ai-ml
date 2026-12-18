# Lesson 1 · A dictionary (dict) stores values under LABELS (called keys).
# A list asks "which position?". A dict asks "which label?".
#
#     python3 chapter-05-dictionaries-and-json/stage-1-local/01_dictionaries.py

txn = {"txn_id": "T00004", "amount": 415.22, "merchant": "electronics", "hour": 9, "is_fraud": 0}

print(txn["amount"])            # look up by label -> 415.22
print(txn["merchant"])          # -> electronics

txn["hour"] = 10                # change a value
txn["checked"] = True           # add a new label
print(txn)

print("amount" in txn)          # does this label exist? -> True
print(txn.get("country", "unknown"))   # .get(): ask safely, with a fallback

for key, value in txn.items():  # loop over every label and its value
    print(f"{key:>8}: {value}")
