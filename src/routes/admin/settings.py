from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from src.config.database import get_db
from src.core.dependencies import get_current_admin_user
from src.models.user import User
from src.services.setting_service import SettingService
from src.schemas.setting_schema import SettingCreate, SettingUpdate, SettingOut

router = APIRouter()

@router.get("/", response_model=List[SettingOut])
@router.get("", response_model=List[SettingOut])
def get_settings(
    db: Session = Depends(get_db),
    admin: User = Depends(get_current_admin_user)
):
    service = SettingService(db)
    return service.get_all_settings()

@router.post("/", response_model=SettingOut, status_code=status.HTTP_201_CREATED)
@router.post("", response_model=SettingOut, status_code=status.HTTP_201_CREATED)
def create_setting(
    data: SettingCreate,
    db: Session = Depends(get_db),
    admin: User = Depends(get_current_admin_user)
):
    service = SettingService(db)
    return service.set_setting(data.key, data.value)

@router.put("/{setting_id}", response_model=SettingOut)
def update_setting(
    setting_id: int,
    data: SettingUpdate,
    db: Session = Depends(get_db),
    admin: User = Depends(get_current_admin_user)
):
    service = SettingService(db)
    updated = service.update_setting(setting_id, data.value)
    if not updated:
        raise HTTPException(status_code=404, detail="Setting not found")
    return updated

@router.delete("/{setting_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_setting(
    setting_id: int,
    db: Session = Depends(get_db),
    admin: User = Depends(get_current_admin_user)
):
    service = SettingService(db)
    if not service.delete_setting(setting_id):
        raise HTTPException(status_code=404, detail="Setting not found")