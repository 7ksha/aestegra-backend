from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import List, Optional
from src.config.database import get_db
from src.services.content_service import ContentService
from src.schemas.project_schema import ProjectOut

router = APIRouter()

@router.get("/projects", response_model=List[ProjectOut])
def get_projects(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=100),
    db: Session = Depends(get_db)
):
    content = ContentService(db)
    return content.get_projects(skip, limit, active_only=True)

@router.get("/projects/{project_id}", response_model=ProjectOut)
def get_project(project_id: int, db: Session = Depends(get_db)):
    content = ContentService(db)
    project = content.get_project_by_id(project_id, active_only=True)
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")
    return project