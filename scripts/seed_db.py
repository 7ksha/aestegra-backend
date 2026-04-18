import os
import sys
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.config.database import SessionLocal
from src.models import Setting, Page
import json

def seed_settings():
    db = SessionLocal()
    defaults = [
        {"key": "site_name", "value": "Aestegra"},
        {"key": "site_tagline", "value": "Creative Digital Agency"},
        {"key": "contact_email", "value": "hello@aestegra.com"},
        {"key": "social_facebook", "value": "#"},
        {"key": "social_instagram", "value": "#"},
    ]
    for item in defaults:
        exists = db.query(Setting).filter(Setting.key == item["key"]).first()
        if not exists:
            db.add(Setting(**item))
    db.commit()
    db.close()

def seed_home_page():
    db = SessionLocal()
    home = db.query(Page).filter(Page.slug == "home").first()
    if not home:
        content = {
            "sections": [
                {"type": "hero", "title": "We Build Digital Excellence", "subtitle": "Aestegra", "image": ""},
                {"type": "services", "title": "Our Services", "items": []},
                {"type": "projects", "title": "Recent Work", "items": []}
            ]
        }
        db.add(Page(slug="home", title="Home", content=content, is_published=True))
        db.commit()
    db.close()

if __name__ == "__main__":
    seed_settings()
    seed_home_page()
    print("Database seeded with default settings and home page.")