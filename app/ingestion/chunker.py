
from langchain_text_splitters import RecursiveCharacterTextSplitter


def split_document(text: str, metadata: dict) -> list:
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200,
        separators=["\n\n", "\n", ". ", " ", ""]
    )

    chunks = splitter.split_text(text)

    document_id = metadata["document_id"]

    return [
        {
            "chunk_id": f"{document_id}_chunk_{i}",
            "text": chunk,
            "metadata": metadata.copy()
        }
        for i, chunk in enumerate(chunks)
    ]
