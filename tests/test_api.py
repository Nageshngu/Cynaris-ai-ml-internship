from fastapi.testclient import TestClient
import app

client = TestClient(app.app)

def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"

def test_root():
    assert client.get("/").json()["docs"] == "/docs"

def test_unknown_task():
    assert client.get("/tasks/not-real").status_code == 404
