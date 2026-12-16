from uuid import uuid4

from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_duplicate_upload():
    unique_content = (
        f"Unique API duplicate test {uuid4().hex}. "
        "This document contains information about artificial intelligence."
    ).encode("utf-8")

    first = client.post(
        "/ingest",
        files={"file": ("duplicate_test.txt", unique_content, "text/plain")}
    )

    second = client.post(
        "/ingest",
        files={"file": ("duplicate_test.txt", unique_content, "text/plain")}
    )

    assert first.status_code == 200
    assert first.json()["duplicate"] is False

    assert second.status_code == 200
    assert second.json()["duplicate"] is True
    assert second.json()["chunks_created"] == 0
