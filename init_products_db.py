"""
Create products table in the database
"""
from app.db.session import engine, Base
from app.products.models import Product

def create_products_table():
    """Create the products table"""
    print("Creating products table...")
    Base.metadata.create_all(bind=engine)
    print("✅ Products table created successfully!")

if __name__ == "__main__":
    create_products_table()
