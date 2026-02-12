from app.db.session import engine, Base
from app.products.models import Product

Base.metadata.create_all(bind=engine)
print("Products table created successfully")
