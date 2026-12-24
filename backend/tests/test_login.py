"""The archive has no built-in login. Configure a temporary account per test."""
import secrets

from fastapi.testclient import TestClient

from app.core.config import settings
from app.main import app


def test_login_disabled_without_demo_account():
    response = TestClient(app).post(
        "/auth/login", json={"username": "learner@example.org", "password": ""}
    )
    assert response.status_code == 503


def test_explicit_demo_login_and_profile(monkeypatch):
    monkeypatch.setattr(settings, "DEMO_EMAIL", "learner@example.org")
    monkeypatch.setattr(settings, "DEMO_PASSWORD", secrets.token_urlsafe(24))
    credentials = {"username": settings.DEMO_EMAIL, "password": settings.DEMO_PASSWORD}
    with TestClient(app) as client:
        assert client.post("/auth/login", json={**credentials, "password": ""}).status_code == 401
        assert client.post("/auth/login", json={**credentials, "username": "other@example.org"}).status_code == 401
        login = client.post("/auth/login", json=credentials)
        assert login.status_code == 200
        token = login.json()["access_token"]
        profile = client.get("/me", headers={"Authorization": f"Bearer {token}"})
        assert profile.status_code == 200
        assert profile.json()["email"] == settings.DEMO_EMAIL
