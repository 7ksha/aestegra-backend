from sqlalchemy import Column, Integer, String, Text, Boolean, DateTime, Integer as SQLInt
from sqlalchemy.sql import func
from src.config.database import Base

class Testimonial(Base):
    __tablename__ = "testimonials"

    id = Column(Integer, primary_key=True, index=True)
    author = Column(String(255), nullable=False)
    content = Column(Text, nullable=False)
    rating = Column(SQLInt, default=5)
    company = Column(String(255), nullable=True)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())