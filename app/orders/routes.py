from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.db.dependencies import get_db
from app.orders import service, schemas
from app.auth.dependencies import get_current_user
from app.auth.models import User

router = APIRouter(prefix="/orders", tags=["orders"])


@router.post("/checkout", response_model=schemas.OrderResponse)
def checkout_order(
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    try:
        return service.checkout(db, user.id)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.get("", response_model=list[schemas.OrderResponse])
def get_orders(
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    return service.get_user_orders(db, user.id)


@router.get("/{order_id}", response_model=schemas.OrderResponse)
def get_order(
    order_id: int,
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    order = service.get_order(db, order_id, user.id)
    if not order:
        raise HTTPException(status_code=404, detail="Order not found")
    return order
