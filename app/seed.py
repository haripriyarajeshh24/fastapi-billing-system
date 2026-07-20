from sqlalchemy.orm import Session

from app.database import SessionLocal
from app.models import Product


def seed_products(db: Session):
    sample_products = [
        {
            "product_id": "P001",
            "name": "Rice",
            "available_stock": 100,
            "price": 50.0,
            "tax_percentage": 5.0,
        },
        {
            "product_id": "P002",
            "name": "Milk",
            "available_stock": 200,
            "price": 40.0,
            "tax_percentage": 5.0,
        },
        {
            "product_id": "P003",
            "name": "Bread",
            "available_stock": 150,
            "price": 35.0,
            "tax_percentage": 5.0,
        },
        {
            "product_id": "P004",
            "name": "Soap",
            "available_stock": 80,
            "price": 25.0,
            "tax_percentage": 12.0,
        },
        {
            "product_id": "P005",
            "name": "Shampoo",
            "available_stock": 60,
            "price": 120.0,
            "tax_percentage": 18.0,
        },
    ]

    for item in sample_products:
        existing_product = db.query(Product).filter(
            Product.product_id == item["product_id"]
        ).first()

        if not existing_product:
            product = Product(**item)
            db.add(product)

    db.commit()
    print("Sample products seeded successfully.")


if __name__ == "__main__":
    db = SessionLocal()
    try:
        seed_products(db)
    finally:
        db.close()