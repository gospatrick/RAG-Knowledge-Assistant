
from app.retrieval.rag_pipeline import RAGPipeline


class FakeEmbeddingModel:

    def generate_query_embedding(self, question):
        return [0.1, 0.2, 0.3]


class FakeVectorStore:

    def search(self, query_embedding, top_k=3):
        return {
            "documents": [[
                "Machine learning uses data.",
                "Unrelated content.",
                "Machine learning identifies patterns."
            ]],
            "metadatas": [[
                {"filename": "machine_learning.txt"},
                {"filename": "unrelated.txt"},
                {"filename": "machine_learning.txt"}
            ]],
            "distances": [[0.20, 0.55, 0.35]]
        }


def test_retrieval_similarity_filter():
    pipeline = object.__new__(RAGPipeline)

    pipeline.embedding_model = FakeEmbeddingModel()
    pipeline.vector_store = FakeVectorStore()

    results = pipeline.retrieve(
        "What is machine learning?",
        top_k=3,
        min_similarity=0.60
    )

    assert len(results) == 2

    assert all(
        result["similarity"] >= 0.60
        for result in results
    )

    assert results[0]["similarity"] == 0.80
    assert results[1]["similarity"] == 0.65


def test_retrieval_returns_empty_for_low_similarity():
    pipeline = object.__new__(RAGPipeline)

    pipeline.embedding_model = FakeEmbeddingModel()
    pipeline.vector_store = FakeVectorStore()

    results = pipeline.retrieve(
        "Unrelated question",
        top_k=3,
        min_similarity=0.90
    )

    assert results == []
