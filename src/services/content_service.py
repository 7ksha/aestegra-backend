from sqlalchemy.orm import Session
from typing import List, Optional, Dict, Any
from src.repositories.content_repo import (
    ServiceRepository, ProjectRepository, PostRepository,
    TeamRepository, TestimonialRepository, ContactRepository
)
from src.schemas.service_schema import ServiceCreate, ServiceUpdate
from src.schemas.project_schema import ProjectCreate, ProjectUpdate
from src.schemas.post_schema import PostCreate, PostUpdate
from src.schemas.team_schema import TeamMemberCreate, TeamMemberUpdate
from src.schemas.testimonial_schema import TestimonialCreate, TestimonialUpdate
from src.schemas.contact_schema import ContactMessageCreate

class ContentService:
    def __init__(self, db: Session):
        self.db = db
        self.services = ServiceRepository(db)
        self.projects = ProjectRepository(db)
        self.posts = PostRepository(db)
        self.teams = TeamRepository(db)
        self.testimonials = TestimonialRepository(db)
        self.contacts = ContactRepository(db)

    # Services
    def get_services(self, skip=0, limit=100, active_only=False):
        if active_only:
            return self.services.get_active(skip, limit)
        return self.services.get_all(skip, limit)

    def get_service_by_id(self, service_id: int, active_only=False):
        if active_only:
            return self.services.get_by_id_active(service_id)
        return self.services.get_by_id(service_id)

    def create_service(self, data: Dict[str, Any]):
        return self.services.create(data)

    def update_service(self, service_id: int, data: Dict[str, Any]):
        service = self.services.get_by_id(service_id)
        if not service:
            return None
        return self.services.update(service, data)

    def delete_service(self, service_id: int):
        return self.services.delete(service_id)

    # Projects (same pattern)
    def get_projects(self, skip=0, limit=100, active_only=False):
        if active_only:
            return self.projects.get_active(skip, limit)
        return self.projects.get_all(skip, limit)

    def get_project_by_id(self, project_id: int, active_only=False):
        if active_only:
            return self.projects.get_by_id_active(project_id)
        return self.projects.get_by_id(project_id)

    def create_project(self, data: Dict[str, Any]):
        return self.projects.create(data)

    def update_project(self, project_id: int, data: Dict[str, Any]):
        project = self.projects.get_by_id(project_id)
        if not project:
            return None
        return self.projects.update(project, data)

    def delete_project(self, project_id: int):
        return self.projects.delete(project_id)

    # Posts
    def get_posts(self, skip=0, limit=100, active_only=False):
        if active_only:
            return self.posts.get_active(skip, limit)
        return self.posts.get_all(skip, limit)

    def get_post_by_id(self, post_id: int, active_only=False):
        if active_only:
            return self.posts.get_by_id_active(post_id)
        return self.posts.get_by_id(post_id)

    def get_post_by_slug(self, slug: str):
        return self.posts.get_by_slug(slug)

    def create_post(self, data: Dict[str, Any]):
        return self.posts.create(data)

    def update_post(self, post_id: int, data: Dict[str, Any]):
        post = self.posts.get_by_id(post_id)
        if not post:
            return None
        return self.posts.update(post, data)

    def delete_post(self, post_id: int):
        return self.posts.delete(post_id)

    # Team members
    def get_team_members(self, skip=0, limit=100, active_only=False):
        if active_only:
            return self.teams.get_active(skip, limit)
        return self.teams.get_all(skip, limit)

    def create_team_member(self, data: Dict[str, Any]):
        return self.teams.create(data)

    def update_team_member(self, member_id: int, data: Dict[str, Any]):
        member = self.teams.get_by_id(member_id)
        if not member:
            return None
        return self.teams.update(member, data)

    def delete_team_member(self, member_id: int):
        return self.teams.delete(member_id)

    # Testimonials
    def get_testimonials(self, skip=0, limit=100, active_only=False):
        if active_only:
            return self.testimonials.get_active(skip, limit)
        return self.testimonials.get_all(skip, limit)

    def create_testimonial(self, data: Dict[str, Any]):
        return self.testimonials.create(data)

    def update_testimonial(self, testimonial_id: int, data: Dict[str, Any]):
        testimonial = self.testimonials.get_by_id(testimonial_id)
        if not testimonial:
            return None
        return self.testimonials.update(testimonial, data)

    def delete_testimonial(self, testimonial_id: int):
        return self.testimonials.delete(testimonial_id)

    # Contact messages
    def create_contact_message(self, data: Dict[str, Any]):
        return self.contacts.create(data)

    def get_contact_messages(self, skip=0, limit=100):
        return self.contacts.get_all(skip, limit)