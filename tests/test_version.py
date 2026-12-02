from fastapi.testclient import TestClient

from docpilot.main import app

client = TestClient(app)


def test_version_returns_name_version():
    response = client.get("/version")

    assert response.status_code == 200
    data = response.json()
    assert data["name"] == "docpilot"
    assert data["version"] == "0.1.0"
