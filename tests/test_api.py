
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_home():
    response = client.get("/")
    assert response.status_code == 200
    assert "message" in response.json()


def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


def test_empty_question():
    response = client.post(
        "/ask",
        json={"question": ""}
    )
    assert response.status_code == 422


def test_invalid_file():
    response = client.post(
        "/ingest",
        files={
            "file": ("test.exe", b"invalid content")
        }
    )
    assert response.status_code == 400
