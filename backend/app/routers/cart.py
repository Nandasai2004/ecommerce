from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.cart import Cart
from app.models.product import Product
from app.schemas.cart import CartAdd, CartUpdate, CartRemove, CartItemResponse, CartResponse
from app.core.dependencies import get_current_user
from app.models.user import User

router = APIRouter(prefix="/api/cart", tags=["Cart"])


@router.get("", response_model=CartResponse)
def get_cart(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    items = db.query(Cart).filter(Cart.user_id == current_user.id).all()
    total_amount = sum(
        item.quantity * item.product.price for item in items if item.product
    )
    return CartResponse(
        items=[CartItemResponse.model_validate(i) for i in items],
        total_items=len(items),
        total_amount=round(total_amount, 2),
    )


@router.post("/add", response_model=CartItemResponse, status_code=status.HTTP_201_CREATED)
def add_to_cart(
    cart_data: CartAdd,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    product = db.query(Product).filter(
        Product.id == cart_data.product_id, Product.is_active == True
    ).first()
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    if product.stock < cart_data.quantity:
        raise HTTPException(status_code=400, detail="Insufficient stock")

    # Check if item already in cart
    existing = db.query(Cart).filter(
        Cart.user_id == current_user.id,
        Cart.product_id == cart_data.product_id,
    ).first()

    if existing:
        existing.quantity += cart_data.quantity
        db.commit()
        db.refresh(existing)
        return existing
    else:
        cart_item = Cart(
            user_id=current_user.id,
            product_id=cart_data.product_id,
            quantity=cart_data.quantity,
        )
        db.add(cart_item)
        db.commit()
        db.refresh(cart_item)
        return cart_item


@router.put("/update", response_model=CartItemResponse)
def update_cart(
    cart_data: CartUpdate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    cart_item = db.query(Cart).filter(
        Cart.id == cart_data.cart_item_id, Cart.user_id == current_user.id
    ).first()
    if not cart_item:
        raise HTTPException(status_code=404, detail="Cart item not found")
    if cart_data.quantity <= 0:
        db.delete(cart_item)
        db.commit()
        raise HTTPException(status_code=200, detail="Item removed from cart")
    if cart_item.product.stock < cart_data.quantity:
        raise HTTPException(status_code=400, detail="Insufficient stock")
    cart_item.quantity = cart_data.quantity
    db.commit()
    db.refresh(cart_item)
    return cart_item


@router.delete("/remove", status_code=status.HTTP_204_NO_CONTENT)
def remove_from_cart(
    cart_data: CartRemove,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    cart_item = db.query(Cart).filter(
        Cart.id == cart_data.cart_item_id, Cart.user_id == current_user.id
    ).first()
    if not cart_item:
        raise HTTPException(status_code=404, detail="Cart item not found")
    db.delete(cart_item)
    db.commit()
