from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db.dependencies import get_db
from app.cart import service, schemas
from app.auth.dependencies import get_current_user
from app.auth.models import User

router = APIRouter(prefix="/cart", tags=["cart"])


@router.post("/add", response_model=schemas.CartResponse)
def add_item(
    product_id: int,
    quantity: int,
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    return service.add_to_cart(db, user.id, product_id, quantity)


@router.get("", response_model=schemas.CartResponse)
def get_cart(
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    return service.get_cart(db, user.id)


@router.delete("/clear")
def clear_cart(
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    service.clear_cart(db, user.id)
    return {"message": "Cart cleared"}
