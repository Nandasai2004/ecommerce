from pydantic import BaseModel
from typing import Optional
from app.schemas.product import ProductResponse


class CartAdd(BaseModel):
    product_id: int
    quantity: int = 1


class CartUpdate(BaseModel):
    cart_item_id: int
    quantity: int


class CartRemove(BaseModel):
    cart_item_id: int


class CartItemResponse(BaseModel):
    id: int
    product_id: int
    quantity: int
    product: Optional[ProductResponse] = None

    model_config = {"from_attributes": True}


class CartResponse(BaseModel):
    items: list[CartItemResponse]
    total_items: int
    total_amount: float
