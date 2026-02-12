"""
Quick verification script to test database and owner account
"""
from sqlalchemy.orm import Session
from app.db.session import SessionLocal
from app.db.models import User

def verify_owner():
    """Verify owner account exists in database"""
    db = SessionLocal()
    
    try:
        # Find owner
        owner = db.query(User).filter(User.is_owner == 1).first()
        
        if owner:
            print("✅ Owner Account Found!")
            print(f"   Email: {owner.email}")
            print(f"   Username: {owner.username}")
            print(f"   Is Admin: {bool(owner.is_admin)}")
            print(f"   Is Owner: {bool(owner.is_owner)}")
            print(f"   Is Active: {bool(owner.is_active)}")
            print(f"   Created: {owner.created_at}")
            return True
        else:
            print("❌ No owner account found!")
            return False
            
    finally:
        db.close()


def verify_database():
    """Verify database connection and tables"""
    from app.db.models import Base
    from app.db.session import engine
    
    try:
        # Check connection
        with engine.connect() as conn:
            print("✅ Database connection successful!")
        
        # List tables
        print("\n📊 Database Tables:")
        for table_name in Base.metadata.tables.keys():
            print(f"   - {table_name}")
        
        return True
    except Exception as e:
        print(f"❌ Database connection failed: {e}")
        return False


if __name__ == "__main__":
    print("=" * 60)
    print("E-COMMERCE DATABASE VERIFICATION")
    print("=" * 60)
    print()
    
    if verify_database():
        print()
        verify_owner()
        
    print()
    print("=" * 60)
