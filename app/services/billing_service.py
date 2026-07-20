from fastapi import HTTPException
from sqlalchemy.orm import Session

from app import crud


def calculate_bill(db: Session, product_ids, quantities):

    bill_items = []

    subtotal = 0
    total_tax = 0

    for product_id, qty in zip(product_ids, quantities):

        product = crud.get_product_by_product_id(db, product_id)

        if product is None:
            raise HTTPException(
                status_code=404,
                detail=f"Product {product_id} not found"
            )

        if qty > product.available_stock:
            raise HTTPException(
                status_code=400,
                detail=(
                    f"Only {product.available_stock} "
                    f"units available for {product.name}"
                )
            )

        item_total = product.price * qty

        tax_amount = item_total * product.tax_percentage / 100

        grand_total = item_total + tax_amount

        subtotal += item_total
        total_tax += tax_amount

        bill_items.append({
            "product_id": product.product_id,
            "product_name": product.name,
            "quantity": qty,
            "unit_price": product.price,
            "tax_percentage": product.tax_percentage,
            "tax_amount": round(tax_amount, 2),
            "total_price": round(grand_total, 2)
        })

    return {
        "items": bill_items,
        "subtotal": round(subtotal, 2),
        "tax": round(total_tax, 2),
        "grand_total": round(subtotal + total_tax, 2)
    }