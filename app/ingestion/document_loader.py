
import hashlib
from pathlib import Path

from pypdf import PdfReader
from docx import Document


def load_document(
    file_path: str,
    original_filename: str | None = None
) -> dict:
    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError(f"File not found: {path}")

    # Generate a stable ID from the original file contents.
    file_hash = hashlib.sha256(path.read_bytes()).hexdigest()

    extension = path.suffix.lower()

    if extension == ".txt":
        text = path.read_text(encoding="utf-8")

    elif extension == ".pdf":
        reader = PdfReader(str(path))
        text = "\n".join(
            page.extract_text() or "" for page in reader.pages
        )

    elif extension == ".docx":
        document = Document(str(path))
        text = "\n".join(
            paragraph.text for paragraph in document.paragraphs
        )

    else:
        raise ValueError(f"Unsupported file type: {extension}")

    if not text.strip():
        raise ValueError("The document contains no extractable text.")

    return {
        "text": text,
        "metadata": {
            "document_id": file_hash,
            "filename": original_filename or path.name,
            "file_type": extension
        }
    }
