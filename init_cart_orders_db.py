"""
Create cart and orders tables in the database
"""
from app.db.session import engine, Base
# Import all models so SQLAlchemy knows about them
from app.auth.models import User  # noqa
from app.products.models import Product  # noqa
from app.cart.models import Cart, CartItem  # noqa
from app.orders.models import Order, OrderItem  # noqa


def create_cart_and_order_tables():
    """Create the cart and orders tables"""
    print("Creating cart and orders tables...")
    Base.metadata.create_all(bind=engine)
    print("✅ Cart and orders tables created successfully!")


if __name__ == "__main__":
    create_cart_and_order_tables()
