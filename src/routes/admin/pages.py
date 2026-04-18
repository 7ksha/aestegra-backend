from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from src.config.database import get_db
from src.core.dependencies import get_current_admin_user
from src.models.user import User
from src.services.page_service import PageService
from src.schemas.page_schema import PageCreate, PageUpdate, PageOut

router = APIRouter()

@router.get("/", response_model=List[PageOut])
@router.get("", response_model=List[PageOut])
def get_pages(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
    admin: User = Depends(get_current_admin_user)
):
    service = PageService(db)
    return service.get_pages(skip, limit)

@router.post("/", response_model=PageOut, status_code=status.HTTP_201_CREATED)
@router.post("", response_model=PageOut, status_code=status.HTTP_201_CREATED)
def create_page(
    data: PageCreate,
    db: Session = Depends(get_db),
    admin: User = Depends(get_current_admin_user)
):
    service = PageService(db)
    return service.create_page(data.dict())

@router.put("/{page_id}", response_model=PageOut)
def update_page(
    page_id: int,
    data: PageUpdate,
    db: Session = Depends(get_db),
    admin: User = Depends(get_current_admin_user)
):
    service = PageService(db)
    updated = service.update_page(page_id, data.dict(exclude_unset=True))
    if not updated:
        raise HTTPException(status_code=404, detail="Page not found")
    return updated

@router.delete("/{page_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_page(
    page_id: int,
    db: Session = Depends(get_db),
    admin: User = Depends(get_current_admin_user)
):
    service = PageService(db)
    if not service.delete_page(page_id):
        raise HTTPException(status_code=404, detail="Page not found")