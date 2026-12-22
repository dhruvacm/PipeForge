"""Automated test suite for the PipeForge Flask application."""

from pathlib import Path
import sys

import pytest

PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from app import app  # noqa: E402


@pytest.fixture
def client():
    """Provide a Flask test client configured for testing."""
    app.config["TESTING"] = True
    with app.test_client() as test_client:
        yield test_client


def test_homepage_returns_200(client):
    """Homepage route should return HTTP 200 OK."""
    response = client.get("/")
    assert response.status_code == 200


def test_homepage_contains_pipeforge(client):
    """Homepage HTML should display the PipeForge title and pipeline content."""
    response = client.get("/")
    body = response.get_data(as_text=True)
    assert "PipeForge" in body
    assert "Automated Build and Deployment Pipeline" in body


def test_health_endpoint_returns_200(client):
    """Health check endpoint should return HTTP 200 OK."""
    response = client.get("/health")
    assert response.status_code == 200


def test_health_endpoint_returns_healthy_status(client):
    """Health check endpoint should return expected JSON payload."""
    response = client.get("/health")
    data = response.get_json()
    assert data is not None
    assert data["status"] == "healthy"
    assert data["application"] == "PipeForge"
    assert "version" in data


def test_api_status_returns_200(client):
    """API status endpoint should return HTTP 200 OK."""
    response = client.get("/api/status")
    assert response.status_code == 200


def test_api_status_returns_application_name(client):
    """API status endpoint should identify PipeForge and include metadata."""
    response = client.get("/api/status")
    data = response.get_json()
    assert data is not None
    assert data["application"] == "PipeForge"
    assert "version" in data
    assert "environment" in data
    assert "message" in data


def test_api_status_returns_running_status(client):
    """API status endpoint should report running status."""
    response = client.get("/api/status")
    data = response.get_json()
    assert data is not None
    assert data["status"] == "running"


def test_environment_variable_overrides(client, monkeypatch):
    """Version and environment should reflect runtime environment variables."""
    monkeypatch.setenv("APP_VERSION", "2.1.0")
    monkeypatch.setenv("ENVIRONMENT", "Production")

    health_data = client.get("/health").get_json()
    status_data = client.get("/api/status").get_json()

    assert health_data["version"] == "2.1.0"
    assert status_data["version"] == "2.1.0"
    assert status_data["environment"] == "Production"
