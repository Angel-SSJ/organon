import pytest

from api.schemas import OrderIn
from services import orders


def test_rejects_non_positive_total():
    with pytest.raises(ValueError):
        orders.place_order(OrderIn(customer="ada", total_cents=0))


def test_shipped_order_cannot_be_cancelled(monkeypatch):
    from models.order import Order

    monkeypatch.setattr(orders.repo, "get", lambda _id: Order("ada", 500, "shipped", 1))
    with pytest.raises(ValueError):
        orders.cancel_order(1)
