from pydantic import BaseModel


class BillItem(BaseModel):
    product_id: str
    product_name: str
    quantity: int
    unit_price: float
    tax_percentage: float
    tax_amount: float
    total_price: float