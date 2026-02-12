"""
Drop all tables and recreate them with new schema
"""
from app.auth.models import User  # Import from new location
from app.db.session import Base, engine


def reset_db():
    """Drop all tables and recreate them"""
    print("Dropping all existing tables...")
    Base.metadata.drop_all(bind=engine)
    print("✓ Tables dropped!")
    
    print("Creating new tables...")
    Base.metadata.create_all(bind=engine)
    print("✓ Database reset successfully!")


if __name__ == "__main__":
    confirm = input("⚠ This will DELETE ALL DATA in the database. Continue? (yes/no): ")
    if confirm.lower() == "yes":
        reset_db()
        print("\n✅ Database has been reset. Run init_db.py to create owner account.")
    else:
        print("❌ Operation cancelled.")
