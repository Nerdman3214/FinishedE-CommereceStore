"""
Drop all tables manually using CASCADE
"""
from app.db.session import engine


def reset_db_cascade():
    """Drop all tables using CASCADE"""
    with engine.connect() as conn:
        print("Dropping all tables with CASCADE...")
        conn.execute(text("DROP TABLE IF EXISTS order_items CASCADE"))
        conn.execute(text("DROP TABLE IF EXISTS orders CASCADE"))
        conn.execute(text("DROP TABLE IF EXISTS cart_items CASCADE"))
        conn.execute(text("DROP TABLE IF EXISTS products CASCADE"))
        conn.execute(text("DROP TABLE IF EXISTS users CASCADE"))
        conn.commit()
    print("✓ All tables dropped!")


if __name__ == "__main__":
    from sqlalchemy import text
    confirm = input("⚠ This will DELETE ALL DATA. Continue? (yes/no): ")
    if confirm.lower() == "yes":
        reset_db_cascade()
        print("\n✅ Database reset. Run init_auth_db.py to create tables.")
    else:
        print("❌ Operation cancelled.")
