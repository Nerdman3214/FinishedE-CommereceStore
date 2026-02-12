from app.db.session import engine, Base
from app.auth.models import User
from app.products.models import Product
from app.cart.models import Cart, CartItem
from app.orders.models import Order, OrderItem

Base.metadata.create_all(bind=engine)
print("✅ Cart and orders tables created successfully!")
