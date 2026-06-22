from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import func
from app.database import get_db
from app.models.user import User
from app.models.product import Product
from app.models.order import Order, OrderStatus
from app.schemas.user import UserResponse
from app.schemas.order import OrderResponse
from app.core.dependencies import get_admin_user
from pydantic import BaseModel
from typing import Optional
from datetime import datetime

router = APIRouter(prefix="/api/admin", tags=["Admin"])


class DashboardStats(BaseModel):
    total_users: int
    total_products: int
    total_orders: int
    total_revenue: float
    pending_orders: int
    recent_orders: list[OrderResponse]
    top_products: list[dict]


@router.get("/dashboard", response_model=DashboardStats)
def get_dashboard(
    db: Session = Depends(get_db),
    _: User = Depends(get_admin_user),
):
    total_users = db.query(User).filter(User.role == "user").count()
    total_products = db.query(Product).filter(Product.is_active == True).count()
    total_orders = db.query(Order).count()
    pending_orders = db.query(Order).filter(Order.status == OrderStatus.pending).count()

    revenue_result = db.query(func.sum(Order.total_amount)).filter(
        Order.status != OrderStatus.cancelled
    ).scalar()
    total_revenue = float(revenue_result or 0.0)

    recent_orders = (
        db.query(Order).order_by(Order.order_date.desc()).limit(10).all()
    )

    # Top selling products by quantity
    from app.models.order import OrderItem
    from sqlalchemy import desc
    top_products_query = (
        db.query(
            Product.id,
            Product.name,
            Product.price,
            Product.image_url,
            func.sum(OrderItem.quantity).label("total_sold"),
        )
        .join(OrderItem, Product.id == OrderItem.product_id)
        .group_by(Product.id, Product.name, Product.price, Product.image_url)
        .order_by(desc("total_sold"))
        .limit(5)
        .all()
    )
    top_products = [
        {
            "id": row.id,
            "name": row.name,
            "price": row.price,
            "image_url": row.image_url,
            "total_sold": int(row.total_sold),
        }
        for row in top_products_query
    ]

    return DashboardStats(
        total_users=total_users,
        total_products=total_products,
        total_orders=total_orders,
        total_revenue=total_revenue,
        pending_orders=pending_orders,
        recent_orders=[OrderResponse.model_validate(o) for o in recent_orders],
        top_products=top_products,
    )


@router.get("/users", response_model=list[UserResponse])
def list_users(
    db: Session = Depends(get_db),
    _: User = Depends(get_admin_user),
):
    return db.query(User).order_by(User.created_at.desc()).all()


@router.put("/users/{user_id}/role", response_model=UserResponse)
def update_user_role(
    user_id: int,
    role: str,
    db: Session = Depends(get_db),
    _: User = Depends(get_admin_user),
):
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        from fastapi import HTTPException
        raise HTTPException(status_code=404, detail="User not found")
    user.role = role
    db.commit()
    db.refresh(user)
    return user
