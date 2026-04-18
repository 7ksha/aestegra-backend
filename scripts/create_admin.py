import os
import sys
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.config.database import SessionLocal
from src.models.user import User, UserRole
from src.core.security import get_password_hash
from dotenv import load_dotenv
load_dotenv()

def create_admin():
    db = SessionLocal()
    email = os.getenv("FIRST_ADMIN_EMAIL", "admin@example.com")
    password = os.getenv("FIRST_ADMIN_PASSWORD", "admin123")
    name = os.getenv("FIRST_ADMIN_NAME", "Super Admin")

    existing = db.query(User).filter(User.email == email).first()
    if existing:
        print("Admin already exists")
        return

    admin = User(
        email=email,
        name=name,
        hashed_password=get_password_hash(password),
        role=UserRole.ADMIN,
        is_active=True
    )
    db.add(admin)
    db.commit()
    print(f"Admin created: {email} / {password}")

if __name__ == "__main__":
    create_admin()