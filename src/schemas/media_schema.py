from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class MediaBase(BaseModel):
    filename: str
    original_name: str
    mime_type: str
    size: int
    url: str
    uploaded_by: Optional[int] = None

class MediaCreate(MediaBase):
    pass

class MediaOut(MediaBase):
    id: int
    created_at: datetime

    class Config:
        from_attributes = True