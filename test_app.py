"""Unit tests for the Flask application.

Run locally with ``pytest`` or inside Docker (see README.md).
"""

import pytest

from app import create_app


@pytest.fixture()
def client():
    """Provide a Flask test client backed by a fresh app instance."""
    app = create_app()
    app.config.update(TESTING=True)
    with app.test_client() as test_client:
        yield test_client


def test_health_returns_ok(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.get_json() == {"status": "ok", "service": "test-docker"}


def test_greet_returns_message(client):
    response = client.get("/greet/Docker")
    assert response.status_code == 200
    assert response.get_json() == {"message": "Hello, Docker!"}


def test_unknown_route_returns_404(client):
    response = client.get("/does-not-exist")
    assert response.status_code == 404
