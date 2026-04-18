from fastapi import APIRouter, Depends, Request
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates
from pathlib import Path
from src.core.dependencies import get_current_admin_user
from src.models.user import User

router = APIRouter()
templates = Jinja2Templates(directory="src/static/admin")

# Login page – no authentication required
@router.get("/", response_class=HTMLResponse)
def login_page(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})

# All following routes require admin authentication
@router.get("/dashboard", response_class=HTMLResponse)
def dashboard(request: Request, admin: User = Depends(get_current_admin_user)):
    return templates.TemplateResponse("dashboard.html", {"request": request, "user": admin})

@router.get("/pages", response_class=HTMLResponse)
def pages_view(request: Request, admin: User = Depends(get_current_admin_user)):
    return templates.TemplateResponse("pages.html", {"request": request})

# Add similar routes for services, projects, blog, media, settings if needed
@router.get("/services", response_class=HTMLResponse)
def services_view(request: Request, admin: User = Depends(get_current_admin_user)):
    return templates.TemplateResponse("services.html", {"request": request})

@router.get("/projects", response_class=HTMLResponse)
def projects_view(request: Request, admin: User = Depends(get_current_admin_user)):
    return templates.TemplateResponse("projects.html", {"request": request})

@router.get("/blog", response_class=HTMLResponse)
def blog_view(request: Request, admin: User = Depends(get_current_admin_user)):
    return templates.TemplateResponse("blog.html", {"request": request})

@router.get("/media", response_class=HTMLResponse)
def media_view(request: Request, admin: User = Depends(get_current_admin_user)):
    return templates.TemplateResponse("media.html", {"request": request})

@router.get("/settings", response_class=HTMLResponse)
def settings_view(request: Request, admin: User = Depends(get_current_admin_user)):
    return templates.TemplateResponse("settings.html", {"request": request})