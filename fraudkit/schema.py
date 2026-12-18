"""What a valid transaction looks like (Chapter 11).

A dataclass is a class that mostly holds data. Python writes the boring
parts (__init__, a readable print-out, ==) for you.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass

from fraudkit.errors import DataError

MERCHANTS: tuple[str, ...] = ("electronics", "fuel", "grocery", "online", "travel")
COLUMNS: tuple[str, ...] = ("txn_id", "amount", "merchant", "hour", "is_fraud")


@dataclass(frozen=True)          # frozen=True: once made, it can't be changed by accident
class Transaction:
    amount: float | None         # None means "blank in the file"
    merchant: str
    hour: int
    txn_id: str = ""

    def __post_init__(self) -> None:
        """Runs right after a Transaction is made: refuse bad values early."""
        if self.merchant not in MERCHANTS:
            raise DataError(f"unknown merchant {self.merchant!r}; expected one of {', '.join(MERCHANTS)}")
        if not 0 <= self.hour <= 23:
            raise DataError(f"hour must be 0-23, got {self.hour}")
        if self.amount is not None and self.amount <= 0:
            raise DataError(f"amount must be positive, got {self.amount}")

    @classmethod
    def from_dict(cls, row: dict) -> Transaction:
        """Build a Transaction from a CSV-style dict, where every value is text."""
        try:
            amount = float(row["amount"]) if str(row.get("amount", "")).strip() else None
            return cls(amount=amount, merchant=str(row["merchant"]), hour=int(row["hour"]),
                       txn_id=str(row.get("txn_id", "")))
        except KeyError as err:
            raise DataError(f"missing field {err.args[0]!r}") from err
        except ValueError as err:
            raise DataError(f"bad value in row {row}: {err}") from err

    def to_dict(self) -> dict:
        return asdict(self)
