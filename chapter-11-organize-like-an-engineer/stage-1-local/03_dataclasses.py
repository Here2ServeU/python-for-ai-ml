# Lesson 3 · A dataclass: a class that mostly HOLDS data. Python writes the boring parts.
#
#     python3 chapter-11-organize-like-an-engineer/stage-1-local/03_dataclasses.py
from dataclasses import dataclass


@dataclass(frozen=True)          # frozen=True: can't be changed after it's made
class Payment:
    txn_id: str
    amount: float
    merchant: str
    hour: int

    def __post_init__(self):     # runs right after it's made: check the values
        if not 0 <= self.hour <= 23:
            raise ValueError(f"hour must be 0-23, got {self.hour}")


p = Payment("T00004", 415.22, "electronics", 9)
print(p)                          # a readable print-out, for free
print(p.amount)                   # attributes with a dot, not ["amount"]
print(p == Payment("T00004", 415.22, "electronics", 9))   # True: compares the values

try:
    Payment("T99999", 10.0, "fuel", 30)
except ValueError as err:
    print("refused:", err)        # bad data is stopped at the door
