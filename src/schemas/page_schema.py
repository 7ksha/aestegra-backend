from pydantic import BaseModel
from typing import Optional, Dict, Any
from datetime import datetime

class PageBase(BaseModel):
    slug: str
    title: str
    meta_description: Optional[str] = None
    content: Dict[str, Any] = {}
    is_published: bool = True

class PageCreate(PageBase):
    pass

class PageUpdate(BaseModel):
    slug: Optional[str] = None
    title: Optional[str] = None
    meta_description: Optional[str] = None
    content: Optional[Dict[str, Any]] = None
    is_published: Optional[bool] = None

class PageOut(PageBase):
    id: int
    created_at: datetime
    updated_at: Optional[datetime]

    class Config:
        from_attributes = True