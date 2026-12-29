from pydantic import BaseModel


class OrderIn(BaseModel):
    customer: str
    total_cents: int


class OrderOut(BaseModel):
    id: int
    customer: str
    total_cents: int
    status: str
