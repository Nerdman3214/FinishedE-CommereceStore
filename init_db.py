"""
Database initialization and owner creation script
Run this once to create tables and add the owner account
"""
from app.db.models import Base
from app.db.session import engine
from app.auth.service import get_password_hash
from sqlalchemy.orm import Session
from app.db.models import User


def init_db():
    """Create all database tables"""
    print("Creating database tables...")
    Base.metadata.create_all(bind=engine)
    print("✓ Database tables created successfully!")


def create_owner(db: Session, email: str, username: str, password: str):
    """Create the owner account"""
    # Check if owner already exists
    existing_owner = db.query(User).filter(User.is_owner == 1).first()
    if existing_owner:
        print(f"⚠ Owner already exists: {existing_owner.email}")
        return existing_owner
    
    # Create owner user
    hashed_password = get_password_hash(password)
    owner = User(
        email=email,
        username=username,
        hashed_password=hashed_password,
        is_active=1,
        is_admin=1,
        is_owner=1
    )
    
    db.add(owner)
    db.commit()
    db.refresh(owner)
    print(f"✓ Owner account created: {owner.email}")
    return owner


if __name__ == "__main__":
    # Initialize database
    init_db()
    
    # Create owner account
    from app.db.session import SessionLocal
    db = SessionLocal()
    
    try:
        owner = create_owner(
            db=db,
            email="owner@ecommerce.com",
            username="owner",
            password="owner123"  # Change this password!
        )
        print("\n" + "="*50)
        print("Database initialized successfully!")
        print("="*50)
        print(f"\nOwner Credentials:")
        print(f"  Email: owner@ecommerce.com")
        print(f"  Password: owner123")
        print(f"\n⚠ Please change the owner password after first login!")
    finally:
        db.close()
