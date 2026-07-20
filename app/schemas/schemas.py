from pydantic import BaseModel


class ProductBase(BaseModel):
    product_id: str
    name: str
    available_stock: int
    price: float
    tax_percentage: float


class ProductCreate(ProductBase):
    pass


class ProductResponse(ProductBase):
    id: int

    model_config = {
        "from_attributes": True
    }