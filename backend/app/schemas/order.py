from pydantic import BaseModel
from typing import Optional
from datetime import datetime
from app.models.order import OrderStatus
from app.schemas.product import ProductResponse
from app.schemas.user import UserResponse


class OrderItemCreate(BaseModel):
    product_id: int
    quantity: int


class OrderCreate(BaseModel):
    shipping_address: str


class OrderStatusUpdate(BaseModel):
    order_id: int
    status: OrderStatus


class OrderItemResponse(BaseModel):
    id: int
    product_id: int
    quantity: int
    price: float
    product: Optional[ProductResponse] = None

    model_config = {"from_attributes": True}


class OrderResponse(BaseModel):
    id: int
    order_number: str
    user_id: int
    total_amount: float
    status: OrderStatus
    shipping_address: str
    order_date: datetime
    items: list[OrderItemResponse] = []
    user: Optional[UserResponse] = None

    model_config = {"from_attributes": True}


class OrderListResponse(BaseModel):
    orders: list[OrderResponse]
    total: int
