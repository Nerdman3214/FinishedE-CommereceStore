"""
Test script for auth dependencies
Run this to test the new get_current_user and require_admin dependencies
"""

from app.db.session import SessionLocal
from app.auth.models import User
from app.auth.security import hash_password

def create_admin_user():
    """Create an admin user for testing"""
    db = SessionLocal()
    
    # Check if admin already exists
    existing = db.query(User).filter(User.email == "admin@ecommerce.com").first()
    if existing:
        print(f"✅ Admin user already exists: {existing.email} (role: {existing.role})")
        db.close()
        return
    
    # Create new admin user
    admin = User(
        email="admin@ecommerce.com",
        password_hash=hash_password("admin123"),
        role="admin"
    )
    
    db.add(admin)
    db.commit()
    db.refresh(admin)
    
    print(f"✅ Created admin user: {admin.email}")
    print(f"   Password: admin123")
    print(f"   Role: {admin.role}")
    
    db.close()

def list_all_users():
    """List all users in the database"""
    db = SessionLocal()
    users = db.query(User).all()
    
    print("\n📋 All Users:")
    print("-" * 50)
    for user in users:
        print(f"ID: {user.id} | Email: {user.email} | Role: {user.role}")
    print("-" * 50)
    
    db.close()

if __name__ == "__main__":
    print("🔧 Setting up test users...\n")
    create_admin_user()
    list_all_users()
    
    print("\n✅ Setup complete!")
    print("\n📝 Test Checklist:")
    print("1. Start server: uvicorn app.main:app --reload --port 8003")
    print("2. Open Swagger: http://127.0.0.1:8003/docs")
    print("3. Login as owner@ecommerce.com / owner123")
    print("4. Copy the access_token")
    print("5. Click 'Authorize' button, paste: Bearer <token>")
    print("6. Test GET /auth/profile (should work)")
    print("7. Test GET /auth/admin/test (should fail - owner is not admin)")
    print("8. Login as admin@ecommerce.com / admin123")
    print("9. Test GET /auth/admin/test (should work!)")
