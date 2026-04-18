from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pathlib import Path

from src.config.database import engine, Base
from src.routes import auth
from src.routes.public import home, services, projects, blog, pages
from src.routes.admin import (
    users, services as admin_services, projects as admin_projects,
    posts as admin_posts, pages as admin_pages, media, settings, dashboard
)

app = FastAPI(title="Aestegra CMS API", version="1.0.0")

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Public routes
app.include_router(auth.router, prefix="/api/v1/auth", tags=["Authentication"])
app.include_router(home.router, prefix="/api/v1", tags=["Public"])
app.include_router(services.router, prefix="/api/v1", tags=["Public"])
app.include_router(projects.router, prefix="/api/v1", tags=["Public"])
app.include_router(blog.router, prefix="/api/v1", tags=["Public"])
app.include_router(pages.router, prefix="/api/v1", tags=["Public"])

# Admin routes
app.include_router(dashboard.router, prefix="/admin", tags=["Admin Dashboard"])
app.include_router(users.router, prefix="/api/v1/admin/users", tags=["Admin Users"])
app.include_router(admin_services.router, prefix="/api/v1/admin/services", tags=["Admin Services"])
app.include_router(admin_projects.router, prefix="/api/v1/admin/projects", tags=["Admin Projects"])
app.include_router(admin_posts.router, prefix="/api/v1/admin/posts", tags=["Admin Posts"])
app.include_router(admin_pages.router, prefix="/api/v1/admin/pages", tags=["Admin Pages"])
app.include_router(media.router, prefix="/api/v1/admin/media", tags=["Admin Media"])
app.include_router(settings.router, prefix="/api/v1/admin/settings", tags=["Admin Settings"])

# Serve uploaded files
app.mount("/uploads", StaticFiles(directory="src/uploads"), name="uploads")

# Serve static admin dashboard files
app.mount("/static", StaticFiles(directory="src/static"), name="static")

@app.get("/")
def root():
    return {"message": "Aestegra CMS API is running", "docs": "/docs"}

# Create tables (only for development, use migrations in production)
@app.on_event("startup")
def on_startup():
    Base.metadata.create_all(bind=engine)