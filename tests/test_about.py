from fastapi.testclient import TestClient

from main import app

client = TestClient(app)


def test_about_returns_project_info():
    response = client.get("/about")
    # write your two assertions here
    assert response.status_code == 200
    assert response.json()["project"] == "Nexora"