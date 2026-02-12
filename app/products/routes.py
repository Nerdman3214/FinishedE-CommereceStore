from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db.dependencies import get_db
from app.products import service, schemas
from app.auth.dependencies import require_admin

router = APIRouter(prefix="/products", tags=["products"])


@router.get("", response_model=list[schemas.ProductResponse])
def list_products(db: Session = Depends(get_db)):
    return service.get_products(db)


@router.get("/{product_id}", response_model=schemas.ProductResponse)
def product_detail(product_id: int, db: Session = Depends(get_db)):
    return service.get_product(db, product_id)


@router.post("", response_model=schemas.ProductResponse)
def create_product(
    product: schemas.ProductCreate,
    db: Session = Depends(get_db),
    admin=Depends(require_admin),
):
    return service.create_product(db, product)
