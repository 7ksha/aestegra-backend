from pydantic import BaseModel
from typing import Optional, Dict
from datetime import datetime

class TeamMemberBase(BaseModel):
    name: str
    position: str
    bio: Optional[str] = None
    image: Optional[str] = None
    social_links: Optional[Dict[str, str]] = {}
    order: int = 0
    is_active: bool = True

class TeamMemberCreate(TeamMemberBase):
    pass

class TeamMemberUpdate(BaseModel):
    name: Optional[str] = None
    position: Optional[str] = None
    bio: Optional[str] = None
    image: Optional[str] = None
    social_links: Optional[Dict[str, str]] = None
    order: Optional[int] = None
    is_active: Optional[bool] = None

class TeamMemberOut(TeamMemberBase):
    id: int
    created_at: datetime
    updated_at: Optional[datetime]

    class Config:
        from_attributes = True