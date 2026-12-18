# Lesson 2 · A list of dicts is a TABLE: one dict per row.
# This is the most common shape of data in all of AI.
#
#     python3 chapter-05-dictionaries-and-json/stage-1-local/02_list_of_dicts.py

rows = [
    {"txn_id": "T00004", "amount": 415.22, "merchant": "electronics", "is_fraud": 0},
    {"txn_id": "T00007", "amount": None,   "merchant": "electronics", "is_fraud": 1},
    {"txn_id": "T00008", "amount": 62.79,  "merchant": "grocery",     "is_fraud": 0},
]

print(len(rows), "rows")
print(rows[1]["txn_id"])                         # row 1, column "txn_id" -> T00007

frauds = [r for r in rows if r["is_fraud"] == 1]
print("fraud rows:", [r["txn_id"] for r in frauds])

# Counting by group: the most useful pattern in data work.
counts = {}
for r in rows:
    m = r["merchant"]
    counts[m] = counts.get(m, 0) + 1             # start at 0 the first time we see m
print(counts)                                    # {'electronics': 2, 'grocery': 1}
