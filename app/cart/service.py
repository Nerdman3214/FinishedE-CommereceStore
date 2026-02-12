from sqlalchemy.orm import Session
from app.cart.models import Cart, CartItem


def get_or_create_cart(db: Session, user_id: int):
    cart = db.query(Cart).filter(Cart.user_id == user_id).first()

    if not cart:
        cart = Cart(user_id=user_id)
        db.add(cart)
        db.commit()
        db.refresh(cart)

    return cart


def add_to_cart(db: Session, user_id: int, product_id: int, quantity: int):
    cart = get_or_create_cart(db, user_id)

    item = (
        db.query(CartItem)
        .filter(CartItem.cart_id == cart.id,
                CartItem.product_id == product_id)
        .first()
    )

    if item:
        item.quantity += quantity
    else:
        item = CartItem(
            cart_id=cart.id,
            product_id=product_id,
            quantity=quantity,
        )
        db.add(item)

    db.commit()
    return cart


def get_cart(db: Session, user_id: int):
    return db.query(Cart).filter(Cart.user_id == user_id).first()


def clear_cart(db: Session, user_id: int):
    cart = get_cart(db, user_id)
    if cart:
        db.query(CartItem).filter(CartItem.cart_id == cart.id).delete()
        db.commit()
    return cart
