from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from src.config.database import get_db
from src.services.content_service import ContentService
from src.services.setting_service import SettingService
from src.services.page_service import PageService

router = APIRouter()

@router.get("/home")
def get_home_data(db: Session = Depends(get_db)):
    content = ContentService(db)
    settings = SettingService(db)
    pages = PageService(db)

    # Get home page content from CMS
    home_page = pages.get_page_by_slug("home", published_only=True)
    if not home_page:
        home_page = {"slug": "home", "content": {"sections": []}}

    return {
        "page": home_page,
        "settings": {
            "site_name": settings.get_setting("site_name", "Aestegra"),
            "site_tagline": settings.get_setting("site_tagline", ""),
        },
        "services": content.get_services(active_only=True, limit=6),
        "projects": content.get_projects(active_only=True, limit=6),
        "testimonials": content.get_testimonials(active_only=True, limit=5),
        "team": content.get_team_members(active_only=True, limit=10),
    }