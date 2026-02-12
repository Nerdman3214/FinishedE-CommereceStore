"""
Initialize database with new auth structure
This will create the users table with role-based authentication
"""
from app.auth.models import User
from app.db.session import Base, engine
from app.auth.security import hash_password
from sqlalchemy.orm import Session
from app.db.session import SessionLocal


def init_db():
    """Create all database tables"""
    print("Creating database tables...")
    Base.metadata.create_all(bind=engine)
    print("✓ Database tables created successfully!")


def create_owner(db: Session, email: str, password: str):
    """Create the owner account"""
    # Check if owner already exists
    existing_owner = db.query(User).filter(User.role == "owner").first()
    if existing_owner:
        print(f"⚠ Owner already exists: {existing_owner.email}")
        return existing_owner
    
    # Create owner user
    owner = User(
        email=email,
        password_hash=hash_password(password),
        role="owner"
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
    db = SessionLocal()
    
    try:
        owner = create_owner(
            db=db,
            email="owner@ecommerce.com",
            password="owner123"
        )
        print("\n" + "="*50)
        print("Database initialized successfully!")
        print("="*50)
        print("\nOwner Credentials:")
        print("  Email: owner@ecommerce.com")
        print("  Password: owner123")
        print("\n⚠ Please change the owner password after first login!")
    finally:
        db.close()
