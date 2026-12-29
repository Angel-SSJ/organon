from api.schemas import OrderIn, OrderOut
from models.order import Order
from repositories import orders as repo


def place_order(data: OrderIn) -> OrderOut:
    if data.total_cents <= 0:
        raise ValueError("total must be positive")
    order = repo.insert(Order(customer=data.customer, total_cents=data.total_cents))
    return OrderOut(**order.__dict__)


def cancel_order(order_id: int) -> OrderOut:
    order = repo.get(order_id)
    if order is None:
        raise LookupError(order_id)
    if order.status == "shipped":
        raise ValueError("a shipped order cannot be cancelled")
    order.status = "cancelled"
    repo.save(order)
    return OrderOut(**order.__dict__)
