from decimal import Decimal
from pathlib import Path

from orders import read_orders, summarize


def test_monthly_paid_total():
    orders = read_orders(Path(__file__).with_name("orders.csv"))
    assert len(orders) == 134
    assert any(not r.paid for r in orders)
    assert summarize(orders, "2025-02") == (128, Decimal("36820.00"))
    assert summarize(orders, "2025-01") == (2, Decimal("534.19"))
    assert summarize(orders, "2024-02") == (1, Decimal("18.95"))
    assert summarize(orders, "2024-11") == (0, 0)
