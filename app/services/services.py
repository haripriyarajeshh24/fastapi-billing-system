from fastapi import HTTPException
from sqlalchemy.orm import Session

from app import crud


def get_products(db: Session):
    return crud.get_all_products(db)


def get_product(db: Session, product_id: str):
    product = crud.get_product_by_product_id(db, product_id)

    if product is None:
        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )

    return product