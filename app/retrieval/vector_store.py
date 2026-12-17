
import chromadb


class VectorStore:

    def __init__(self, persist_directory="vectorstore"):
        self.client = chromadb.PersistentClient(
            path=persist_directory
        )

        self.collection = self.client.get_or_create_collection(
            name="knowledge_base",
            metadata={"hnsw:space": "cosine"}
        )

    def add_documents(self, chunks, embeddings):

        if not chunks:
            return

        self.collection.upsert(
            ids=[chunk["chunk_id"] for chunk in chunks],
            documents=[chunk["text"] for chunk in chunks],
            embeddings=embeddings,
            metadatas=[chunk["metadata"] for chunk in chunks]
        )

    def document_exists(self, document_id: str) -> bool:

        result = self.collection.get(
            where={"document_id": document_id},
            limit=1
        )

        return len(result["ids"]) > 0

    def search(self, query_embedding, top_k=3, where=None):

        total_documents = self.collection.count()

        if total_documents == 0:
            return {
                "documents": [[]],
                "metadatas": [[]],
                "distances": [[]]
            }

        return self.collection.query(
            query_embeddings=[query_embedding],
            n_results=min(top_k, total_documents),
            where=where,
            include=["documents", "metadatas", "distances"]
        )
