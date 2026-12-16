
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

    def retrieve(self, question: str, top_k: int = 3):

        if not question.strip():
            raise ValueError("Question cannot be empty.")

        query_embedding = (
            self.embedding_model.generate_query_embedding(question)
        )

        results = self.vector_store.search(
            query_embedding,
            top_k=top_k
        )

        documents = results.get("documents", [[]])[0]
        metadatas = results.get("metadatas", [[]])[0]

        return [
            {
                "content": content,
                "metadata": metadata
            }
            for content, metadata in zip(documents, metadatas)
        ]
