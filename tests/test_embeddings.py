
from app.ingestion.embedding_model import EmbeddingModel
from app.retrieval.vector_store import VectorStore

texts = [
    "Artificial Intelligence creates intelligent machines.",
    "Machine Learning learns patterns from data.",
    "Deep Learning uses neural networks."
]

metadata = {"filename": "sample.txt", "file_type": ".txt"}

chunks = [
    {
        "chunk_id": f"sample.txt_chunk_{i}",
        "text": text,
        "metadata": metadata
    }
    for i, text in enumerate(texts)
]

embedding_model = EmbeddingModel()

embeddings = embedding_model.generate_embeddings(texts)

print("Embedding dimensions:", len(embeddings[0]))

vector_store = VectorStore()

vector_store.add_documents(chunks, embeddings)

query = "How do computers learn from data?"

query_embedding = embedding_model.generate_query_embedding(query)

results = vector_store.search(query_embedding, top_k=3)

print("\nSearch results:")

for document in results["documents"][0]:
    print("-", document)
