
import re

from app.ingestion.document_loader import load_document
from app.ingestion.chunker import split_document
from app.ingestion.embedding_model import EmbeddingModel
from app.retrieval.vector_store import VectorStore


class RAGPipeline:

    def __init__(self):
        self.embedding_model = EmbeddingModel()
        self.vector_store = VectorStore()

    def ingest_document(
        self,
        file_path: str,
        original_filename: str | None = None
    ):
        document = load_document(
            file_path,
            original_filename=original_filename
        )

        document_id = document["metadata"]["document_id"]

        if self.vector_store.document_exists(document_id):
            return {
                "chunks_created": 0,
                "duplicate": True,
                "document_id": document_id
            }

        chunks = split_document(
            document["text"],
            document["metadata"]
        )

        texts = [chunk["text"] for chunk in chunks]

        embeddings = self.embedding_model.generate_embeddings(texts)

        self.vector_store.add_documents(chunks, embeddings)

        return {
            "chunks_created": len(chunks),
            "duplicate": False,
            "document_id": document_id
        }

    def retrieve(
        self,
        question: str,
        top_k: int = 3,
        min_similarity: float = 0.60
    ):

        if not question.strip():
            raise ValueError("Question cannot be empty.")

        query_embedding = (
            self.embedding_model.generate_query_embedding(question)
        )

        # Detect an explicitly requested week.
        week_match = re.search(
            r"\bweek\s+(\d{1,2})\b",
            question,
            re.IGNORECASE
        )

        if week_match:
            requested_week = f"Week {week_match.group(1)}"

            results = self.vector_store.search(
                query_embedding,
                top_k=top_k,
                where={"week": requested_week}
            )

            effective_threshold = 0.0

        else:
            results = self.vector_store.search(
                query_embedding,
                top_k=top_k
            )

            effective_threshold = min_similarity

        documents = results.get("documents", [[]])[0]
        metadatas = results.get("metadatas", [[]])[0]
        distances = results.get("distances", [[]])[0]

        retrieved_chunks = []

        for content, metadata, distance in zip(
            documents,
            metadatas,
            distances
        ):
            similarity = 1 - distance

            if similarity >= effective_threshold:
                retrieved_chunks.append({
                    "content": content,
                    "metadata": metadata,
                    "distance": distance,
                    "similarity": similarity
                })

        return retrieved_chunks
