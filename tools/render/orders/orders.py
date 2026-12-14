"""Monthly roll-up for paid orders. CSV amounts are in yuan."""
import csv
from decimal import Decimal
from pathlib import Path
from typing import NamedTuple


class Order(NamedTuple):
    month: str
    paid: bool
    amount: Decimal


def read_orders(path):
    with Path(path).open(encoding="utf-8", newline="") as source:
        return [
            Order(row["date"][:7], row["status"] == "paid", Decimal(row["amount"]))
            for row in csv.DictReader(source)
        ]


def summarize(orders, month):
    paid = [r for r in orders if r.paid and r.month == month]
    return len(paid), sum(r.amount for r in paid)


if __name__ == "__main__":
    # The terminal scene is dated 24 February 2025.
    ledger = read_orders(Path(__file__).with_name("orders.csv"))
    count, total = summarize(ledger, "2025-02")
    print(f"{count} 笔 · ¥ {total:,.0f}")
