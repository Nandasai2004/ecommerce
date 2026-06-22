import uuid
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.order import Order, OrderItem, OrderStatus
from app.models.cart import Cart
from app.models.product import Product
from app.schemas.order import OrderCreate, OrderResponse, OrderListResponse, OrderStatusUpdate
from app.core.dependencies import get_current_user, get_admin_user
from app.models.user import User

router = APIRouter(prefix="/api/orders", tags=["Orders"])


def generate_order_number() -> str:
    return f"ORD-{uuid.uuid4().hex[:8].upper()}"


@router.post("", response_model=OrderResponse, status_code=status.HTTP_201_CREATED)
def place_order(
    order_data: OrderCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    # Get cart items
    cart_items = db.query(Cart).filter(Cart.user_id == current_user.id).all()
    if not cart_items:
        raise HTTPException(status_code=400, detail="Cart is empty")

    total_amount = 0.0
    order_items_data = []

    for cart_item in cart_items:
        product = db.query(Product).filter(
            Product.id == cart_item.product_id, Product.is_active == True
        ).first()
        if not product:
            raise HTTPException(status_code=400, detail=f"Product {cart_item.product_id} not available")
        if product.stock < cart_item.quantity:
            raise HTTPException(
                status_code=400,
                detail=f"Insufficient stock for {product.name}",
            )
        item_total = product.price * cart_item.quantity
        total_amount += item_total
        order_items_data.append({
            "product": product,
            "quantity": cart_item.quantity,
            "price": product.price,
        })

    # Create order
    order = Order(
        user_id=current_user.id,
        total_amount=round(total_amount, 2),
        order_number=generate_order_number(),
        shipping_address=order_data.shipping_address,
        status=OrderStatus.pending,
    )
    db.add(order)
    db.flush()

    # Create order items and update stock
    for item_data in order_items_data:
        order_item = OrderItem(
            order_id=order.id,
            product_id=item_data["product"].id,
            quantity=item_data["quantity"],
            price=item_data["price"],
        )
        db.add(order_item)
        item_data["product"].stock -= item_data["quantity"]

    # Clear cart
    db.query(Cart).filter(Cart.user_id == current_user.id).delete()
    db.commit()
    db.refresh(order)
    return order


@router.get("", response_model=OrderListResponse)
def get_my_orders(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    orders = db.query(Order).filter(Order.user_id == current_user.id).order_by(Order.order_date.desc()).all()
    return OrderListResponse(orders=[OrderResponse.model_validate(o) for o in orders], total=len(orders))


@router.get("/all", response_model=OrderListResponse)
def get_all_orders(
    db: Session = Depends(get_db),
    _: User = Depends(get_admin_user),
):
    orders = db.query(Order).order_by(Order.order_date.desc()).all()
    return OrderListResponse(orders=[OrderResponse.model_validate(o) for o in orders], total=len(orders))


@router.get("/{order_id}", response_model=OrderResponse)
def get_order(
    order_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    order = db.query(Order).filter(Order.id == order_id).first()
    if not order:
        raise HTTPException(status_code=404, detail="Order not found")
    # Non-admin users can only see their own orders
    if current_user.role != "admin" and order.user_id != current_user.id:
        raise HTTPException(status_code=403, detail="Access denied")
    return order


@router.put("/status", response_model=OrderResponse)
def update_order_status(
    status_data: OrderStatusUpdate,
    db: Session = Depends(get_db),
    _: User = Depends(get_admin_user),
):
    order = db.query(Order).filter(Order.id == status_data.order_id).first()
    if not order:
        raise HTTPException(status_code=404, detail="Order not found")
    order.status = status_data.status
    db.commit()
    db.refresh(order)
    return order
