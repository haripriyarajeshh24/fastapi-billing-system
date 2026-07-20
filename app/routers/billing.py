from fastapi import (APIRouter, Depends, Form, 
                     Request, HTTPException,BackgroundTasks)
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session
from app.services.billing_service import calculate_bill
from app.services.denomination_service import calculate_denominations
from app.services.email_service import send_invoice_email
from app.models import Purchase
from app.models import PurchaseItem

from app.database import get_db
from app import crud

router = APIRouter()

templates = Jinja2Templates(directory="app/templates")


@router.post("/generate-bill")
def generate_bill(
    request: Request,
    background_tasks: BackgroundTasks,
    customer_email: str = Form(...),
    product_id: list[str] = Form(...),
    quantity: list[int] = Form(...),
    paid_amount: float = Form(...),
    d500: int = Form(0),
    d200: int = Form(0),
    d100: int = Form(0),
    d50: int = Form(0),
    d20: int = Form(0),
    d10: int = Form(0),
    d5: int = Form(0),
    d2: int = Form(0),
    d1: int = Form(0),
    db: Session = Depends(get_db),
):

    bill = calculate_bill(
        db=db,
        product_ids=product_id,
        quantities=quantity
    )

    if paid_amount < bill["grand_total"]:
        raise HTTPException(
            status_code=400,
            detail=(
                f"Paid amount ({paid_amount}) is less than "
                f"the grand total ({bill['grand_total']})."
            )
        )

    balance = paid_amount - bill["grand_total"]
    
    available_denominations = {
        500: d500,
        200: d200,
        100: d100,
        50: d50,
        20: d20,
        10: d10,
        5: d5,
        2: d2,
        1: d1
    }
    change = calculate_denominations(
        balance,
        available_denominations
    )

    if change is None:
        raise HTTPException(
            status_code=400,
            detail="Insufficient denominations available."
        )
    
    purchase = Purchase(
    customer_email=customer_email,
    subtotal=bill["subtotal"],
    total_tax=bill["tax"],
    grand_total=bill["grand_total"],
    paid_amount=paid_amount,
    balance_amount=balance
)

    try:
        db.add(purchase)
        db.flush()

        background_tasks.add_task(
        send_invoice_email,
        customer_email,
        bill
        )

        for item in bill["items"]:

            purchase_item = PurchaseItem(
                purchase_id=purchase.id,
                product_id=item["product_id"],
                product_name=item["product_name"],
                quantity=item["quantity"],
                unit_price=item["unit_price"],
                tax_percentage=item["tax_percentage"],
                total_price=item["total_price"]
            )

            db.add(purchase_item)

            product = crud.get_product_by_product_id(
                db,
                item["product_id"]
            )

            product.available_stock -= item["quantity"]

        db.commit()
        db.refresh(purchase)

    except Exception as e:
        db.rollback()
        raise HTTPException(
            status_code=500,
            detail=str(e)
        )

    return templates.TemplateResponse(
        request=request,
        name="bill.html",
        context={
            "request": request,
            "bill": bill,
            "customer_email": customer_email,
            "paid_amount": paid_amount,
            "balance": balance,
            "change": change
        }
    )


@router.get("/history")
def purchase_history(
    request: Request,
    db: Session = Depends(get_db)
):

    purchases = crud.get_all_purchases(db)

    return templates.TemplateResponse(
        request=request,
        name="history.html",
        context={
            "request": request,
            "purchases": purchases
        }
    )


@router.get("/history/{purchase_id}")
def purchase_details(
    purchase_id: int,
    request: Request,
    db: Session = Depends(get_db)
):

    purchase = crud.get_purchase_by_id(
        db,
        purchase_id
    )

    if not purchase:
        raise HTTPException(
            status_code=404,
            detail="Purchase not found"
        )

    items = crud.get_purchase_items(
        db,
        purchase_id
    )

    return templates.TemplateResponse(
        request=request,
        name="purchase_details.html",
        context={
            "request": request,
            "purchase": purchase,
            "items": items
        }
    )