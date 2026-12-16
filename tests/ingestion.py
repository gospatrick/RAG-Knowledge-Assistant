
from app.ingestion.document_loader import load_document
from app.ingestion.chunker import split_document

document = load_document("data/documents/sample.txt")

chunks = split_document(
    document["text"],
    document["metadata"]
)

print("Filename:", document["metadata"]["filename"])
print("Total chunks:", len(chunks))

for chunk in chunks:
    print("\nChunk ID:", chunk["chunk_id"])
    print("Content:", chunk["text"])
