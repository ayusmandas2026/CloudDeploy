from fastapi.testclient import TestClient

from app import __version__
from app.main import SERVICE_NAME, app

client = TestClient(app)


def test_root_endpoint():
    response = client.get("/")

    assert response.status_code == 200
    data = response.json()
    assert data["project"] == "CloudDeploy"
    assert data["message"] == "Containerized CI/CD Deployment Platform"
    assert data["status"] == "running"
    assert "environment" in data


def test_health_endpoint():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "healthy"}


def test_version_endpoint():
    response = client.get("/version")

    assert response.status_code == 200
    assert response.json() == {
        "version": __version__,
        "service": SERVICE_NAME,
    }


def test_openapi_version_matches_package():
    response = client.get("/openapi.json")

    assert response.status_code == 200
    assert response.json()["info"]["version"] == __version__
