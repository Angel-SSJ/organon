from dataclasses import dataclass


@dataclass
class Order:
    customer: str
    total_cents: int
    status: str = "new"
    id: int | None = None
