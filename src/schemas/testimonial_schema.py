from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class TestimonialBase(BaseModel):
    author: str
    content: str
    rating: int = 5
    company: Optional[str] = None
    is_active: bool = True

class TestimonialCreate(TestimonialBase):
    pass

class TestimonialUpdate(BaseModel):
    author: Optional[str] = None
    content: Optional[str] = None
    rating: Optional[int] = None
    company: Optional[str] = None
    is_active: Optional[bool] = None

class TestimonialOut(TestimonialBase):
    id: int
    created_at: datetime

    class Config:
        from_attributes = True