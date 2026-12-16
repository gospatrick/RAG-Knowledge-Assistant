
from app.retrieval.rag_pipeline import RAGPipeline

rag = RAGPipeline()

# Step 1: Ingest the sample document
count = rag.ingest_document(
    "data/documents/sample.txt"
)

print("Document ingestion completed.")
print("Chunks stored:", count)

# Step 2: Ask a question
question = "How do computers learn from data?"

results = rag.retrieve(question, top_k=3)

# Step 3: Display retrieved information
print("\nQuestion:", question)
print("\nRetrieved Context:")

for i, result in enumerate(results, start=1):
    print(f"\nResult {i}:")
    print(result["content"])
    print("Source:", result["metadata"]["filename"])
