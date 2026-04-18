from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime

class ProjectBase(BaseModel):
    title: str
    description: str
    image: Optional[str] = None
    client: Optional[str] = None
    date: Optional[str] = None
    technologies: Optional[List[str]] = []
    url: Optional[str] = None
    order: int = 0
    is_active: bool = True

class ProjectCreate(ProjectBase):
    pass

class ProjectUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    image: Optional[str] = None
    client: Optional[str] = None
    date: Optional[str] = None
    technologies: Optional[List[str]] = None
    url: Optional[str] = None
    order: Optional[int] = None
    is_active: Optional[bool] = None

class ProjectOut(ProjectBase):
    id: int
    created_at: datetime
    updated_at: Optional[datetime]

    class Config:
        from_attributes = True