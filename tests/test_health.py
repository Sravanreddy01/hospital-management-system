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
