from fastapi import FastAPI
from app.api.routes import router

app = FastAPI(
    title="RAG Knowledge Assistant API",
    description="Document-based question answering using RAG.",
    version="1.0.0"
)

app.include_router(router)


@app.get("/")
def home():
    return {
        "message": "RAG Knowledge Assistant API is running"
    }


@app.get("/health")
def health():
    return {
        "status": "healthy"
    }