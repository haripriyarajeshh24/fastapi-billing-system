from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.schemas import ProductResponse
from app.services import services

router = APIRouter(
    prefix="/products",
    tags=["Products"]
)


@router.get("/", response_model=list[ProductResponse])
def get_products(db: Session = Depends(get_db)):
    return services.get_products(db)


@router.get("/{product_id}", response_model=ProductResponse)
def get_product(product_id: str,
                db: Session = Depends(get_db)):
    return services.get_product(db, product_id)