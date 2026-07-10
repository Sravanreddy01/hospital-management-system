"""Smoke tests for CI."""

import pytest

from app import create_app


@pytest.fixture()
def app():
    test_app = create_app("testing")
    test_app.config.update(TESTING=True)
    return test_app


@pytest.fixture()
def client(app):
    return app.test_client()


def test_health_endpoint_returns_success(client):
    response = client.get("/health")
    assert response.status_code == 200
    payload = response.get_json()
    assert payload["service"] == "Hospital Management System"
    assert payload["status"] in ("healthy", "degraded")


def test_api_health_endpoint_returns_success(client):
    response = client.get("/api/v1/health")
    assert response.status_code == 200
    payload = response.get_json()
    assert payload["status"] == "healthy"


def test_login_page_loads(client):
    response = client.get("/auth/login")
    assert response.status_code == 200
    assert b"Login" in response.data
