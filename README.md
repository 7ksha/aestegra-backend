# Aestegra CMS Backend

Production‑ready Headless CMS + REST API for the Aestegra company website. Built with **FastAPI**, **PostgreSQL**, **SQLAlchemy**, **JWT**, and a full admin dashboard.

## Features

- ✅ Dynamic page builder (JSON‑based sections)
- ✅ Manage services, projects, blog posts, team members, testimonials
- ✅ Media library with file upload
- ✅ Site settings (key‑value store)
- ✅ JWT authentication with admin/editor roles
- ✅ Fully documented REST API (`/docs`)
- ✅ Dockerized for easy deployment

## Tech Stack

- FastAPI (Python 3.11)
- PostgreSQL 15
- SQLAlchemy ORM + Alembic migrations
- JWT (python‑jose)
- Password hashing (bcrypt)
- Tailwind CSS admin dashboard

## Quick Start

### Using Docker (recommended)

1. Clone the repository and copy environment file:
   ```bash
   cp .env.example .env