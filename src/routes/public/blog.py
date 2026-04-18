from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import List
from src.config.database import get_db
from src.services.content_service import ContentService
from src.schemas.post_schema import PostOut

router = APIRouter()

@router.get("/blog", response_model=List[PostOut])
def get_posts(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=100),
    db: Session = Depends(get_db)
):
    content = ContentService(db)
    return content.get_posts(skip, limit, active_only=True)

@router.get("/blog/{slug}", response_model=PostOut)
def get_post_by_slug(slug: str, db: Session = Depends(get_db)):
    content = ContentService(db)
    post = content.get_post_by_slug(slug)
    if not post or not post.is_active:
        raise HTTPException(status_code=404, detail="Post not found")
    return post