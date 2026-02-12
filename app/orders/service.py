from sqlalchemy.orm import Session
from app.cart.models import Cart, CartItem
from app.orders.models import Order, OrderItem
from app.products.models import Product


def checkout(db: Session, user_id: int):
    cart = db.query(Cart).filter(Cart.user_id == user_id).first()

    if not cart or not cart.items:
        raise Exception("Cart is empty")

    total = 0

    order = Order(user_id=user_id, total_price=0)
    db.add(order)
    db.flush()

    for item in cart.items:
        product = db.query(Product).get(item.product_id)

        if product.stock_quantity < item.quantity:
            raise Exception("Not enough inventory")

        product.stock_quantity -= item.quantity

        total += product.price * item.quantity

        order_item = OrderItem(
            order_id=order.id,
            product_id=product.id,
            quantity=item.quantity,
            price_at_purchase=product.price,
        )

        db.add(order_item)

    order.total_price = total

    db.query(CartItem).filter(CartItem.cart_id == cart.id).delete()

    db.commit()
    return order


def get_user_orders(db: Session, user_id: int):
    return db.query(Order).filter(Order.user_id == user_id).all()


def get_order(db: Session, order_id: int, user_id: int):
    return (
        db.query(Order)
        .filter(Order.id == order_id, Order.user_id == user_id)
        .first()
    )
