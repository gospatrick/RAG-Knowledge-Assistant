from pathlib import Path
from uuid import uuid4

from fastapi import APIRouter, UploadFile, File, HTTPException

from app.api.schemas import (
    QuestionRequest,
    AnswerResponse,
    SourceResponse
)

router = APIRouter()

# Reuse initialized components instead of loading the models
# for every request.
from app.retrieval.rag_pipeline import RAGPipeline
from app.generation.answer_generator import AnswerGenerator

rag = RAGPipeline()
generator = AnswerGenerator()

UPLOAD_DIR = Path("data/documents")
UPLOAD_DIR.mkdir(parents=True, exist_ok=True)

ALLOWED_EXTENSIONS = {".pdf", ".txt", ".docx"}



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
        content = await file.read()

        if not content:
            raise HTTPException(
                status_code=400,
                detail="Uploaded file is empty."
            )

        if len(content) > 10 * 1024 * 1024:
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
            file_path.unlink(missing_ok=True)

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
        file_path.unlink(missing_ok=True)
        raise

    except Exception:
        file_path.unlink(missing_ok=True)
        raise HTTPException(
            status_code=500,
            detail="Document processing failed. Check the server logs."
        )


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

        sources = [
            SourceResponse(
                filename=result["metadata"]["filename"]
            )
            for result in results
        ]

        # Remove duplicate source filenames
        unique_sources = list({
            source.filename: source
            for source in sources
        }.values())

        return AnswerResponse(
            question=question,
            answer=answer,
            sources=unique_sources
        )

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=f"Question processing failed: {error}"
        )