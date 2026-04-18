from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from src.config.database import get_db
from src.core.dependencies import get_current_admin_user
from src.models.user import User
from src.services.content_service import ContentService
from src.schemas.project_schema import ProjectCreate, ProjectUpdate, ProjectOut

router = APIRouter()

@router.get("/", response_model=List[ProjectOut])
@router.get("", response_model=List[ProjectOut])
def get_projects(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
    admin: User = Depends(get_current_admin_user)
):
    content = ContentService(db)
    return content.get_projects(skip, limit)

@router.post("/", response_model=ProjectOut, status_code=status.HTTP_201_CREATED)
@router.post("", response_model=ProjectOut, status_code=status.HTTP_201_CREATED)
def create_project(
    data: ProjectCreate,
    db: Session = Depends(get_db),
    admin: User = Depends(get_current_admin_user)
):
    content = ContentService(db)
    return content.create_project(data.dict())

@router.put("/{project_id}", response_model=ProjectOut)
def update_project(
    project_id: int,
    data: ProjectUpdate,
    db: Session = Depends(get_db),
    admin: User = Depends(get_current_admin_user)
):
    content = ContentService(db)
    updated = content.update_project(project_id, data.dict(exclude_unset=True))
    if not updated:
        raise HTTPException(status_code=404, detail="Project not found")
    return updated

@router.delete("/{project_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_project(
    project_id: int,
    db: Session = Depends(get_db),
    admin: User = Depends(get_current_admin_user)
):
    content = ContentService(db)
    if not content.delete_project(project_id):
        raise HTTPException(status_code=404, detail="Project not found")