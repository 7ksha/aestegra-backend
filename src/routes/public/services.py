from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from src.config.database import get_db
from src.services.content_service import ContentService
from src.schemas.service_schema import ServiceOut

router = APIRouter()

@router.get("/services", response_model=List[ServiceOut])
def get_services(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    service = ContentService(db)
    return service.get_active_services(skip, limit)

@router.get("/services/{service_id}", response_model=ServiceOut)
def get_service(service_id: int, db: Session = Depends(get_db)):
    service = ContentService(db)
    item = service.get_service_by_id(service_id)
    if not item or not item.is_active:
        raise HTTPException(status_code=404, detail="Service not found")
    return item