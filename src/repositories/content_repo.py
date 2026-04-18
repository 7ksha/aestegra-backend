from typing import Type, TypeVar, Generic
from sqlalchemy.orm import Session
from src.models import Service, Project, Post, TeamMember, Testimonial, ContactMessage
from src.repositories.base_repo import BaseRepository

T = TypeVar('T')

class ContentRepository(BaseRepository[T]):
    def __init__(self, model: Type[T], db: Session):
        super().__init__(model, db)

    def get_active(self, skip: int = 0, limit: int = 100):
        return self.db.query(self.model).filter(self.model.is_active == True).offset(skip).limit(limit).all()

    def get_by_id_active(self, id: int):
        return self.db.query(self.model).filter(self.model.id == id, self.model.is_active == True).first()

# Specific repositories for each model
class ServiceRepository(ContentRepository[Service]):
    def __init__(self, db: Session):
        super().__init__(Service, db)

class ProjectRepository(ContentRepository[Project]):
    def __init__(self, db: Session):
        super().__init__(Project, db)

class PostRepository(ContentRepository[Post]):
    def __init__(self, db: Session):
        super().__init__(Post, db)

    def get_by_slug(self, slug: str):
        return self.db.query(Post).filter(Post.slug == slug).first()

class TeamRepository(ContentRepository[TeamMember]):
    def __init__(self, db: Session):
        super().__init__(TeamMember, db)

class TestimonialRepository(ContentRepository[Testimonial]):
    def __init__(self, db: Session):
        super().__init__(Testimonial, db)

class ContactRepository(BaseRepository[ContactMessage]):
    def __init__(self, db: Session):
        super().__init__(ContactMessage, db)