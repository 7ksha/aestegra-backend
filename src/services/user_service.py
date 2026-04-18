from sqlalchemy.orm import Session
from typing import Dict, Any, Optional
from src.repositories.user_repo import UserRepository
from src.core.security import get_password_hash

class UserService:
    def __init__(self, db: Session):
        self.db = db
        self.repo = UserRepository(db)

    def get_users(self, skip: int = 0, limit: int = 100):
        return self.repo.get_all(skip, limit)

    def get_user_by_id(self, user_id: int):
        return self.repo.get_by_id(user_id)

    def get_user_by_email(self, email: str):
        return self.repo.get_by_email(email)

    def create_user(self, data: Dict[str, Any]):
        # Hash password before storing
        if "password" in data:
            data["hashed_password"] = get_password_hash(data.pop("password"))
        return self.repo.create(data)

    def update_user(self, user_id: int, data: Dict[str, Any]):
        user = self.repo.get_by_id(user_id)
        if not user:
            return None
        if "password" in data and data["password"]:
            data["hashed_password"] = get_password_hash(data.pop("password"))
        elif "password" in data:
            del data["password"]
        return self.repo.update(user, data)

    def delete_user(self, user_id: int):
        return self.repo.delete(user_id)