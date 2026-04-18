from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from src.config.database import get_db
from src.core.dependencies import get_current_admin_user
from src.models.user import User
from src.services.content_service import ContentService
from src.schemas.post_schema import PostCreate, PostUpdate, PostOut

router = APIRouter()

@router.get("/", response_model=List[PostOut])
@router.get("", response_model=List[PostOut])
def get_posts(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
    admin: User = Depends(get_current_admin_user)
):
    content = ContentService(db)
    return content.get_posts(skip, limit)

@router.post("/", response_model=PostOut, status_code=status.HTTP_201_CREATED)
@router.post("", response_model=PostOut, status_code=status.HTTP_201_CREATED)
def create_post(
    data: PostCreate,
    db: Session = Depends(get_db),
    admin: User = Depends(get_current_admin_user)
):
    content = ContentService(db)
    return content.create_post(data.dict())

@router.put("/{post_id}", response_model=PostOut)
def update_post(
    post_id: int,
    data: PostUpdate,
    db: Session = Depends(get_db),
    admin: User = Depends(get_current_admin_user)
):
    content = ContentService(db)
    updated = content.update_post(post_id, data.dict(exclude_unset=True))
    if not updated:
        raise HTTPException(status_code=404, detail="Post not found")
    return updated

@router.delete("/{post_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_post(
    post_id: int,
    db: Session = Depends(get_db),
    admin: User = Depends(get_current_admin_user)
):
    content = ContentService(db)
    if not content.delete_post(post_id):
        raise HTTPException(status_code=404, detail="Post not found")