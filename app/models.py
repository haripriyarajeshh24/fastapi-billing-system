from sqlalchemy import (Column, Integer, String, 
                        Float, DateTime, ForeignKey)
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
from app.database import Base


class Product(Base):
    __tablename__ = "products"

    id = Column(Integer, primary_key=True, index=True)

    product_id = Column(String(20), unique=True, nullable=False, index=True)

    name = Column(String(100), nullable=False)

    available_stock = Column(Integer, nullable=False)

    price = Column(Float, nullable=False)

    tax_percentage = Column(Float, nullable=False)


class Purchase(Base):
    __tablename__ = "purchases"

    id = Column(Integer, primary_key=True, index=True)

    customer_email = Column(String(255), nullable=False)

    subtotal = Column(Float, nullable=False)

    total_tax = Column(Float, nullable=False)

    grand_total = Column(Float, nullable=False)

    paid_amount = Column(Float, nullable=False)

    balance_amount = Column(Float, nullable=False)

    created_at = Column(DateTime(timezone=True), server_default=func.now())


class PurchaseItem(Base):
    __tablename__ = "purchase_items"

    id = Column(Integer, primary_key=True, index=True)

    purchase_id = Column(Integer, ForeignKey("purchases.id"))

    product_id = Column(String(20), nullable=False)

    product_name = Column(String(100), nullable=False)

    quantity = Column(Integer, nullable=False)

    unit_price = Column(Float, nullable=False)

    tax_percentage = Column(Float, nullable=False)

    total_price = Column(Float, nullable=False)

    purchase = relationship("Purchase")