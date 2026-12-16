from uuid import uuid4

from fastapi.testclient import TestClient
import app.api.routes as routes
from app.main import app

client = TestClient(app)


def test_complete_rag_workflow(monkeypatch):
    unique_id = uuid4().hex

    content = (
        f"Integration test {unique_id}. "
        "Machine Learning allows computers to learn "
        "patterns from data without explicit programming."
    ).encode("utf-8")

    # Upload and ingest a real document
    upload = client.post(
        "/ingest",
        files={
            "file": (
                "integration_test.txt",
                content,
                "text/plain"
            )
        }
    )

    assert upload.status_code == 200
    assert upload.json()["duplicate"] is False
    assert upload.json()["chunks_created"] > 0

    # Mock only Gemini answer generation
    def fake_generate_answer(question, retrieved_chunks):
        assert retrieved_chunks
        assert any(
            chunk["metadata"]["filename"] == "integration_test.txt"
            for chunk in retrieved_chunks
        )
        return (
            "Machine Learning allows computers to learn "
            "patterns from data."
        )

    monkeypatch.setattr(
        routes.generator,
        "generate_answer",
        fake_generate_answer
    )

    # Ask a question through the real API
    response = client.post(
        "/ask",
        json={
            "question": "What does Machine Learning allow computers to do?",
            "top_k": 3
        }
    )

    assert response.status_code == 200, response.text

    result = response.json()

    assert result["answer"]
    assert isinstance(result["sources"], list)
    assert any(
        source["filename"] == "integration_test.txt"
        for source in result["sources"]
    )
