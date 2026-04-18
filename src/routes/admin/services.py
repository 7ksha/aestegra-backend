from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from src.config.database import get_db
from src.core.dependencies import get_current_admin_user
from src.models.user import User
from src.services.content_service import ContentService
from src.schemas.service_schema import ServiceCreate, ServiceUpdate, ServiceOut

router = APIRouter()

# GET all services (both slash variants)
@router.get("/", response_model=List[ServiceOut])
@router.get("", response_model=List[ServiceOut])
def get_services(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
    admin: User = Depends(get_current_admin_user)
):
    content_service = ContentService(db)
    return content_service.get_services(skip, limit)

# GET single service
@router.get("/{service_id}", response_model=ServiceOut)
def get_service(
    service_id: int,
    db: Session = Depends(get_db),
    admin: User = Depends(get_current_admin_user)
):
    content_service = ContentService(db)
    service = content_service.get_service_by_id(service_id)
    if not service:
        raise HTTPException(status_code=404, detail="Service not found")
    return service

# POST create service (BOTH slash variants)
@router.post("/", response_model=ServiceOut, status_code=status.HTTP_201_CREATED)
@router.post("", response_model=ServiceOut, status_code=status.HTTP_201_CREATED)
def create_service(
    service_data: ServiceCreate,
    db: Session = Depends(get_db),
    admin: User = Depends(get_current_admin_user)
):
    content_service = ContentService(db)
    return content_service.create_service(service_data.dict())

# PUT update service
@router.put("/{service_id}", response_model=ServiceOut)
def update_service(
    service_id: int,
    service_data: ServiceUpdate,
    db: Session = Depends(get_db),
    admin: User = Depends(get_current_admin_user)
):
    content_service = ContentService(db)
    updated = content_service.update_service(service_id, service_data.dict(exclude_unset=True))
    if not updated:
        raise HTTPException(status_code=404, detail="Service not found")
    return updated

# DELETE service
@router.delete("/{service_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_service(
    service_id: int,
    db: Session = Depends(get_db),
    admin: User = Depends(get_current_admin_user)
):
    content_service = ContentService(db)
    if not content_service.delete_service(service_id):
        raise HTTPException(status_code=404, detail="Service not found")