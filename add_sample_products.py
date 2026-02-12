"""
Add sample products to the database for testing
"""
from app.db.session import SessionLocal
from app.products.models import Product


def add_sample_products():
    """Add sample products for testing"""
    db = SessionLocal()
    
    # Check if products already exist
    existing_count = db.query(Product).count()
    if existing_count > 0:
        print(f"✅ Database already has {existing_count} products")
        list_products(db)
        db.close()
        return
    
    # Sample products
    products = [
        {
            "name": "Laptop",
            "description": "High-performance laptop for professionals",
            "price": 1299.99,
            "stock_quantity": 15,
            "image_url": "https://example.com/laptop.jpg"
        },
        {
            "name": "Wireless Mouse",
            "description": "Ergonomic wireless mouse with precision tracking",
            "price": 29.99,
            "stock_quantity": 50,
            "image_url": "https://example.com/mouse.jpg"
        },
        {
            "name": "Mechanical Keyboard",
            "description": "RGB mechanical keyboard with blue switches",
            "price": 89.99,
            "stock_quantity": 30,
            "image_url": "https://example.com/keyboard.jpg"
        },
        {
            "name": "USB-C Hub",
            "description": "7-in-1 USB-C hub with HDMI and SD card reader",
            "price": 39.99,
            "stock_quantity": 25,
            "image_url": "https://example.com/hub.jpg"
        },
        {
            "name": "Webcam HD",
            "description": "1080p webcam with auto-focus",
            "price": 79.99,
            "stock_quantity": 20,
            "image_url": "https://example.com/webcam.jpg"
        }
    ]
    
    for product_data in products:
        product = Product(**product_data)
        db.add(product)
    
    db.commit()
    print(f"✅ Added {len(products)} sample products!")
    
    list_products(db)
    db.close()


def list_products(db):
    """List all products"""
    products = db.query(Product).all()
    print("\n📦 Products in database:")
    print("-" * 70)
    for p in products:
        print(f"ID: {p.id} | {p.name} - ${p.price} (Stock: {p.stock_quantity})")
    print("-" * 70)


if __name__ == "__main__":
    print("🛒 Adding sample products...\n")
    add_sample_products()
    
    print("\n✅ Setup complete!")
    print("\n📝 Test in Swagger UI:")
    print("1. Open: http://127.0.0.1:8003/docs")
    print("2. Test GET /products (no auth required)")
    print("3. Login as admin@ecommerce.com / admin123")
    print("4. Test POST /products (requires admin)")
