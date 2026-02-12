"""
Database session dependency
"""
from app.db.session import SessionLocal


def get_db():
    """
    Dependency to get database session for FastAPI routes
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
