from pathlib import Path
from tempfile import TemporaryDirectory
from uuid import uuid4

from app.retrieval.rag_pipeline import RAGPipeline


def test_duplicate_document_is_not_ingested_twice():
    rag = RAGPipeline()

    content = (
        f"Unique ingestion test {uuid4().hex}. "
        "This document contains information about artificial intelligence."
    )

    with TemporaryDirectory() as temp_dir:
        first_file = Path(temp_dir) / "first.txt"
        second_file = Path(temp_dir) / "second.txt"

        first_file.write_text(content, encoding="utf-8")
        second_file.write_text(content, encoding="utf-8")

        first_result = rag.ingest_document(
            str(first_file), original_filename="first.txt"
        )

        second_result = rag.ingest_document(
            str(second_file), original_filename="second.txt"
        )

        assert first_result["duplicate"] is False
        assert first_result["chunks_created"] > 0

        assert second_result["duplicate"] is True
        assert second_result["chunks_created"] == 0

        assert first_result["document_id"] == second_result["document_id"]
