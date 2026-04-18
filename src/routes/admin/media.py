from fastapi import APIRouter, Depends, HTTPException, status, UploadFile, File
from sqlalchemy.orm import Session
from typing import List
from src.config.database import get_db
from src.core.dependencies import get_current_admin_user
from src.models.user import User
from src.services.media_service import MediaService
from src.schemas.media_schema import MediaOut

router = APIRouter()

@router.get("/", response_model=List[MediaOut])
@router.get("", response_model=List[MediaOut])
def get_media(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
    admin: User = Depends(get_current_admin_user)
):
    service = MediaService(db)
    return service.get_media(skip, limit)

@router.post("/upload", response_model=MediaOut, status_code=status.HTTP_201_CREATED)
async def upload_file(
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
    admin: User = Depends(get_current_admin_user)
):
    service = MediaService(db)
    return await service.save_upload_file(file, uploaded_by=admin.id)

@router.delete("/{media_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_media(
    media_id: int,
    db: Session = Depends(get_db),
    admin: User = Depends(get_current_admin_user)
):
    service = MediaService(db)
    if not service.delete_media(media_id):
        raise HTTPException(status_code=404, detail="Media not found")