from sqlalchemy.orm import Session
from typing import Dict, Any, Optional
from src.repositories.base_repo import BaseRepository
from src.models.page import Page

class PageRepository(BaseRepository[Page]):
    def __init__(self, db: Session):
        super().__init__(Page, db)

    def get_by_slug(self, slug: str):
        return self.db.query(Page).filter(Page.slug == slug).first()

class PageService:
    def __init__(self, db: Session):
        self.db = db
        self.repo = PageRepository(db)

    def get_pages(self, skip=0, limit=100, published_only=False):
        if published_only:
            return self.db.query(Page).filter(Page.is_published == True).offset(skip).limit(limit).all()
        return self.repo.get_all(skip, limit)

    def get_page_by_slug(self, slug: str, published_only=False):
        page = self.repo.get_by_slug(slug)
        if page and published_only and not page.is_published:
            return None
        return page

    def get_page_by_id(self, page_id: int):
        return self.repo.get_by_id(page_id)

    def create_page(self, data: Dict[str, Any]):
        return self.repo.create(data)

    def update_page(self, page_id: int, data: Dict[str, Any]):
        page = self.repo.get_by_id(page_id)
        if not page:
            return None
        return self.repo.update(page, data)

    def delete_page(self, page_id: int):
        return self.repo.delete(page_id)