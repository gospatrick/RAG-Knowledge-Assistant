# RAG Knowledge Assistant

A document-based question-answering application built using Retrieval-Augmented Generation (RAG). Users can upload PDF, TXT, and DOCX documents, retrieve relevant information, and receive AI-generated answers grounded in the uploaded content.

## Features

- Upload PDF, TXT, and DOCX documents.
- Extract and split document content into chunks.
- Generate embeddings using Sentence Transformers.
- Store and retrieve document chunks using ChromaDB.
- Perform semantic search with similarity filtering.
- Generate grounded answers using Google Gemini.
- Display source filenames and similarity scores.
- Detect duplicate document uploads.
- Support week-aware retrieval for structured learning journals.
- Provide a Streamlit chat interface.
- Expose backend functionality through FastAPI.
- Include automated tests using pytest.

## Technology Stack

| Component | Technology |
|---|---|
| Programming language | Python |
| Backend API | FastAPI |
| Frontend | Streamlit |
| Embedding model | all-MiniLM-L6-v2 |
| Vector database | ChromaDB |
| Language model | Google Gemini |
| Document processing | pypdf, python-docx |
| Text splitting | LangChain Text Splitters |
| Testing | pytest, httpx |

## Project Structure

```text
project-02/
├── app/
│   ├── api/
│   │   ├── routes.py
│   │   └── schemas.py
│   ├── generation/
│   │   └── answer_generator.py
│   ├── ingestion/
│   │   ├── chunker.py
│   │   ├── document_loader.py
│   │   ├── embedding.py
│   │   └── embedding_model.py
│   ├── retrieval/
│   │   ├── rag_pipeline.py
│   │   └── vector_store.py
│   └── main.py
├── data/
│   └── documents/
├── frontend/
│   └── app.py
├── tests/
├── vectorstore/
├── .env.example
├── .gitignore
├── requirements.txt
├── requirements-dev.txt
└── README.md
```

## Requirements

- Python 3.11 or newer, subject to dependency compatibility.
- Google Gemini API key.
- Internet connection for model/API access and initial embedding-model download.

## Installation

Clone the repository:

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd project-02
```

Create a virtual environment:

```powershell
python -m venv .venv
```

Activate it on Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

Install dependencies:

```powershell
python -m pip install --upgrade pip
pip install -r requirements-dev.txt
```

## Environment Configuration

Create a local `.env` file using `.env.example` as a reference.

Configure the required Gemini API credentials and model settings using the variable names expected by `app/generation/answer_generator.py`.

Keep `.env` private. Never commit API keys or credentials to GitHub.

## Running the Application

### 1. Start the FastAPI backend

Open a terminal with the virtual environment activated:

```powershell
uvicorn app.main:app --reload
```

The API will be available at:

```text
http://127.0.0.1:8000
```

Health endpoint:

```text
http://127.0.0.1:8000/health
```

### 2. Start the Streamlit frontend

Open another terminal, activate the virtual environment, and run:

```powershell
streamlit run frontend/app.py
```

By default, the frontend connects to:

```text
http://127.0.0.1:8000
```

To configure another backend URL, set the `RAG_API_URL` environment variable.

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | API status |
| GET | `/health` | Health check |
| POST | `/ingest` | Upload and ingest a document |
| POST | `/ask` | Ask a question about uploaded documents |

### Document Ingestion

The `/ingest` endpoint accepts PDF, TXT, and DOCX files.

- Maximum upload size: 10 MB.
- Duplicate documents are detected using SHA-256 hashes.
- Documents are split into chunks and stored in ChromaDB.

### Question Answering

The `/ask` endpoint accepts:

```json
{
  "question": "What topics were covered in Week 11?",
  "top_k": 3
}
```

The response includes:

- The submitted question.
- The generated answer.
- Source filenames.
- Similarity scores.

## RAG Workflow

1. User uploads a document.
2. The document loader extracts its text.
3. The chunker divides text into manageable sections.
4. The embedding model converts chunks into vectors.
5. ChromaDB stores vectors and metadata.
6. A user submits a question.
7. The question is converted into an embedding.
8. Relevant chunks are retrieved using similarity search and metadata filters.
9. Gemini generates an answer using the retrieved context.
10. The application returns the answer and source information.

## Running Automated Tests

Run the complete test suite:

```powershell
python -m pytest tests -v
```

The tests cover document ingestion, duplicate detection, embeddings, retrieval, generation, API behavior, and evaluation scenarios.

## Data and Security

- `.env` contains private configuration and must not be committed.
- `.env.example` provides a safe configuration template.
- Uploaded documents are excluded from Git tracking.
- ChromaDB runtime data is excluded from Git tracking.
- Python cache and virtual-environment files are excluded from Git tracking.
- Never expose API keys in source code, logs, screenshots, or public repositories.

## Current Project Status

The project includes document ingestion, embedding generation, vector storage, semantic retrieval, Gemini-based answer generation, a FastAPI backend, and a Streamlit frontend.

Automated tests are used to verify core functionality and regression behavior.
