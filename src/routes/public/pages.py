from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from src.config.database import get_db
from src.services.page_service import PageService
from src.schemas.page_schema import PageOut

router = APIRouter()

@router.get("/pages/{slug}", response_model=PageOut)
def get_page(slug: str, db: Session = Depends(get_db)):
    pages = PageService(db)
    page = pages.get_page_by_slug(slug, published_only=True)
    if not page:
        raise HTTPException(status_code=404, detail="Page not found")
    return page