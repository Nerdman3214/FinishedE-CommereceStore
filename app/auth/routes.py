from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.db.dependencies import get_db
from app.auth import schemas, service, dependencies
from app.auth.security import create_access_token
from app.auth.models import User

router = APIRouter(prefix="/auth", tags=["auth"])


@router.post("/register", response_model=schemas.UserResponse, status_code=status.HTTP_201_CREATED)
def register(user: schemas.UserCreate, db: Session = Depends(get_db)):
    """
    Register a new user
    """
    db_user = service.create_user(db, user.email, user.password)
    return db_user


@router.post("/login", response_model=schemas.Token)
def login(user: schemas.UserLogin, db: Session = Depends(get_db)):
    """
    Login user and return JWT access token
    """
    db_user = service.authenticate_user(db, user.email, user.password)

    if not db_user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid credentials"
        )

    token = create_access_token({"sub": str(db_user.id)})

    return {"access_token": token, "token_type": "bearer"}


@router.get("/me", response_model=schemas.UserResponse)
async def get_current_user_info(
    current_user: User = Depends(service.get_current_user)
):
    """
    Get current authenticated user information
    """
    return current_user


# Example: Protected route using new dependencies
@router.get("/profile", response_model=schemas.UserResponse)
def profile(user: User = Depends(dependencies.get_current_user)):
    """
    Example protected route - returns current user profile
    """
    return user


# Example: Admin-only route
@router.get("/admin/test")
def admin_test(admin: User = Depends(dependencies.require_admin)):
    """
    Example admin-only route - requires admin role
    """
    return {
        "message": "Admin access granted!",
        "admin_email": admin.email,
        "role": admin.role
    }
