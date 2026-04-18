import os
import shutil
from pathlib import Path
from datetime import datetime
from fastapi import UploadFile
from sqlalchemy.orm import Session
from typing import Optional
from src.config.settings import settings
from src.repositories.media_repo import MediaRepository
from src.schemas.media_schema import MediaCreate

class MediaService:
    def __init__(self, db: Session):
        self.db = db
        self.repo = MediaRepository(db)

    async def save_upload_file(self, file: UploadFile, uploaded_by: Optional[int] = None):
        # Ensure upload directory exists
        upload_dir = Path(settings.UPLOAD_DIR)
        upload_dir.mkdir(parents=True, exist_ok=True)

        # Generate unique filename
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        safe_filename = f"{timestamp}_{file.filename}"
        file_path = upload_dir / safe_filename

        # Save file
        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)

        # Get file size
        size = file_path.stat().st_size

        # Create media record
        media_data = MediaCreate(
            filename=safe_filename,
            original_name=file.filename,
            mime_type=file.content_type or "application/octet-stream",
            size=size,
            url=f"/uploads/{safe_filename}",
            uploaded_by=uploaded_by
        )
        return self.repo.create(media_data.dict())

    def get_media(self, skip=0, limit=100):
        return self.repo.get_all(skip, limit)

    def get_media_by_id(self, media_id: int):
        return self.repo.get_by_id(media_id)

    def delete_media(self, media_id: int):
        media = self.repo.get_by_id(media_id)
        if not media:
            return False
        # Delete physical file
        file_path = Path(settings.UPLOAD_DIR) / media.filename
        if file_path.exists():
            file_path.unlink()
        return self.repo.delete(media_id)