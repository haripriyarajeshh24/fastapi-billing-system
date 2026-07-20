from sqlalchemy.orm import Session

from app.models import Product, Purchase, PurchaseItem


def get_all_products(db: Session):
    return db.query(Product).all()


def get_product_by_product_id(db: Session, product_id: str):
    return (
        db.query(Product)
        .filter(Product.product_id == product_id)
        .first()
    )

def get_all_purchases(db: Session):
    return (
        db.query(Purchase)
        .order_by(Purchase.created_at.desc())
        .all()
    )

def get_purchase_by_id(db: Session, purchase_id: int):
    return (
        db.query(Purchase)
        .filter(Purchase.id == purchase_id)
        .first()
    )

def get_purchase_items(db: Session, purchase_id: int):
    return (
        db.query(PurchaseItem)
        .filter(PurchaseItem.purchase_id == purchase_id)
        .all()
    )