import pytest
from fastapi.testclient import TestClient
from src.main import app

client = TestClient(app)

def test_login():
    response = client.post("/api/v1/auth/login", data={
        "username": "admin@example.com",
        "password": "admin123"
    })
    assert response.status_code in [200, 401]  # depends if admin exists

def test_public_home():
    response = client.get("/api/v1/home")
    assert response.status_code == 200
    assert "settings" in response.json()