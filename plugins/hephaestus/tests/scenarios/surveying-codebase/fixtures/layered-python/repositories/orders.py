import sqlite3

from models.order import Order

_conn = sqlite3.connect("ledgerline.db")


def insert(order: Order) -> Order:
    cur = _conn.execute(
        "INSERT INTO orders (customer, total_cents, status) VALUES (?, ?, ?)",
        (order.customer, order.total_cents, order.status),
    )
    _conn.commit()
    order.id = cur.lastrowid
    return order


def get(order_id: int) -> Order | None:
    row = _conn.execute(
        "SELECT id, customer, total_cents, status FROM orders WHERE id = ?", (order_id,)
    ).fetchone()
    return Order(*row[1:], id=row[0]) if row else None


def save(order: Order) -> None:
    _conn.execute("UPDATE orders SET status = ? WHERE id = ?", (order.status, order.id))
    _conn.commit()
