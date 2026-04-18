from .auth import router as auth_router
from .public import home_router, services_router, projects_router, blog_router, pages_router
from .admin import users_router, services_router as admin_services_router, projects_router as admin_projects_router, posts_router, pages_router as admin_pages_router, media_router, settings_router, dashboard_router