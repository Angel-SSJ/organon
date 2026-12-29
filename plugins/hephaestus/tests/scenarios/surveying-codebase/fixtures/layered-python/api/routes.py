from fastapi import APIRouter, HTTPException

from api.schemas import OrderIn, OrderOut
from services import orders as order_service

router = APIRouter(prefix="/orders")


@router.post("", response_model=OrderOut)
def create_order(body: OrderIn):
    try:
        return order_service.place_order(body)
    except ValueError as exc:
        raise HTTPException(status_code=422, detail=str(exc))


@router.post("/{order_id}/cancel", response_model=OrderOut)
def cancel_order(order_id: int):
    try:
        return order_service.cancel_order(order_id)
    except LookupError:
        raise HTTPException(status_code=404, detail="order not found")
    except ValueError as exc:
        raise HTTPException(status_code=409, detail=str(exc))
