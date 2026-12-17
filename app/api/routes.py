
import logging
from pathlib import Path
from uuid import uuid4

from fastapi import APIRouter, UploadFile, File, HTTPException

from app.api.schemas import (
    QuestionRequest,
    AnswerResponse,
    SourceResponse
)
from app.retrieval.rag_pipeline import RAGPipeline
from app.generation.answer_generator import AnswerGenerator

logger = logging.getLogger(__name__)

router = APIRouter()

# Reuse initialized components.
rag = RAGPipeline()
generator = AnswerGenerator()

UPLOAD_DIR = Path("data/documents")
UPLOAD_DIR.mkdir(parents=True, exist_ok=True)

ALLOWED_EXTENSIONS = {".pdf", ".txt", ".docx"}
MAX_FILE_SIZE = 10 * 1024 * 1024


@router.post("/ingest")
async def ingest_document(file: UploadFile = File(...)):

    original_filename = Path(file.filename or "document").name
    extension = Path(original_filename).suffix.lower()

    if extension not in ALLOWED_EXTENSIONS:
        raise HTTPException(
            status_code=400,
            detail="Only PDF, TXT and DOCX files are supported."
        )

    filename = f"{uuid4().hex}{extension}"
    file_path = UPLOAD_DIR / filename

    try:
        content = await file.read(MAX_FILE_SIZE + 1)

        if not content:
            raise HTTPException(
                status_code=400,
                detail="Uploaded file is empty."
            )

        if len(content) > MAX_FILE_SIZE:
            raise HTTPException(
                status_code=413,
                detail="Maximum file size is 10 MB."
            )

        file_path.write_bytes(content)

        result = rag.ingest_document(
            str(file_path),
            original_filename=original_filename
        )

        if result["duplicate"]:
            return {
                "message": "This document has already been uploaded.",
                "filename": original_filename,
                "chunks_created": 0,
                "duplicate": True
            }

        return {
            "message": "Document processed successfully.",
            "filename": original_filename,
            "chunks_created": result["chunks_created"],
            "duplicate": False
        }

    except HTTPException:
        raise

    except Exception:
        logger.exception("Document ingestion failed.")

        raise HTTPException(
            status_code=500,
            detail="Document processing failed. Check the server logs."
        )

    finally:
        file_path.unlink(missing_ok=True)
        await file.close()


@router.post("/ask", response_model=AnswerResponse)
def ask_question(request: QuestionRequest):

    question = request.question.strip()

    if not question:
        raise HTTPException(
            status_code=400,
            detail="Question cannot be empty."
        )

    try:
        results = rag.retrieve(
            question,
            top_k=request.top_k
        )

        answer = generator.generate_answer(
            question,
            results
        )

        source_scores = {}

        for result in results:
            filename = result["metadata"]["filename"]
            similarity = result["similarity"]

            if (
                filename not in source_scores
                or similarity > source_scores[filename]
            ):
                source_scores[filename] = similarity

        unique_sources = [
            SourceResponse(
                filename=filename,
                similarity=round(similarity, 4)
            )
            for filename, similarity in source_scores.items()
        ]

        return AnswerResponse(
            question=question,
            answer=answer,
            sources=unique_sources
        )

    except Exception:
        logger.exception("Question processing failed.")

        raise HTTPException(
            status_code=500,
            detail="Question processing failed. Check the server logs."
        )
