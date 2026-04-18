from sqlalchemy.orm import Session
from src.repositories.user_repo import UserRepository
from src.core.security import verify_password, create_access_token
from src.schemas.user_schema import UserCreate

class AuthService:
    def __init__(self, db: Session):
        self.user_repo = UserRepository(db)

    def authenticate(self, email: str, password: str):
        user = self.user_repo.get_by_email(email)
        if not user or not verify_password(password, user.hashed_password):
            return None
        return user

    def create_access_token(self, user_id: int):
        return create_access_token(data={"sub": str(user_id)})

    def register_admin(self, user_data: UserCreate):
        # hash password, check if exists, etc.
        pass