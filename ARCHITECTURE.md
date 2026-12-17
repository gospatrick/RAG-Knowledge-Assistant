# RAG Knowledge Assistant — System Architecture

## 1. Overview

The RAG Knowledge Assistant is a document-based question-answering system built using Retrieval-Augmented Generation (RAG).

It allows users to upload documents, retrieve relevant information through semantic search, and generate answers using Google Gemini.

The application consists of:

- Streamlit frontend
- FastAPI backend
- Document ingestion pipeline
- Embedding generation
- ChromaDB vector storage
- Semantic retrieval
- Gemini answer generation

## 2. High-Level Architecture

```mermaid
flowchart TD
    A[User] --> B[Streamlit Frontend]
    B --> C[FastAPI Backend]
    C --> D[Document Ingestion]
    D --> E[Document Loader]
    E --> F[Text Chunker]
    F --> G[Embedding Model]
    G --> H[ChromaDB Vector Store]

    B --> I[Question Submission]
    I --> C
    C --> J[Retrieval Pipeline]
    J --> G
    J --> H
    H --> K[Retrieved Context]
    K --> L[Gemini Answer Generator]
    L --> M[Answer and Source Information]
    M --> B
```

## 3. Frontend Layer

Technology: Streamlit

Location: `frontend/app.py`

Responsibilities:

- Provide the document upload interface.
- Accept PDF, TXT, and DOCX files.
- Send uploaded documents to the FastAPI ingestion endpoint.
- Accept questions through the chat interface.
- Display generated answers.
- Display source filenames.
- Maintain chat history using Streamlit session state.

The frontend communicates with the backend using HTTP requests.

The backend URL defaults to:

`http://127.0.0.1:8000`

It can be configured through the `RAG_API_URL` environment variable.

## 4. API Layer

Technology: FastAPI

Location: `app/main.py` and `app/api/`

Main endpoints:

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/` | API status |
| GET | `/health` | Health check |
| POST | `/ingest` | Document ingestion |
| POST | `/ask` | Question answering |

The API layer validates requests, manages document uploads, invokes the RAG pipeline, and returns structured responses.

Uploaded files are limited to 10 MB and supported formats are PDF, TXT, and DOCX.

## 5. Document Ingestion Pipeline

Location: `app/ingestion/`

### 5.1 Document Loading

File: `document_loader.py`

Supported formats:

- PDF using pypdf
- DOCX using python-docx
- TXT using Python file handling

The loader extracts text and generates a SHA-256 document identifier.

Document metadata includes:

- Document ID
- Original filename
- File type

### 5.2 Text Chunking

File: `chunker.py`

The extracted text is divided into smaller sections using RecursiveCharacterTextSplitter.

Current configuration:

| Parameter | Value |
|---|---:|
| Chunk size | 1000 characters |
| Chunk overlap | 200 characters |

The chunker also recognizes weekly sections and topic headings.

Each chunk stores:

- Chunk ID
- Text content
- Document ID
- Filename
- File type
- Week
- Topic

Documents without weekly headings are assigned General metadata.

## 6. Embedding Generation

Location: `app/ingestion/embedding_model.py`

Model: `all-MiniLM-L6-v2`

The Sentence Transformers library converts document chunks and user questions into numerical vector representations.

Embedding normalization is enabled.

The generated embeddings are converted into lists before being passed to ChromaDB.

## 7. Vector Storage

Location: `app/retrieval/vector_store.py`

Database: ChromaDB

Storage type: Persistent

Persistence directory:

`vectorstore/`

Collection name:

`knowledge_base`

Distance metric:

`cosine`

The vector store supports:

- Adding or updating document chunks.
- Checking whether a document already exists.
- Retrieving the most relevant chunks.
- Filtering retrieval using metadata.

Document identifiers and chunk identifiers support duplicate detection and consistent storage.

## 8. Retrieval Pipeline

Location: `app/retrieval/rag_pipeline.py`

The retrieval pipeline connects document ingestion, embeddings, and vector storage.

### General retrieval

1. Receive the user's question.
2. Generate a query embedding.
3. Search ChromaDB.
4. Calculate similarity using `1 - distance`.
5. Apply the configured minimum similarity threshold.
6. Return relevant chunks with metadata and similarity scores.

Default configuration:

- Top K: 3
- Minimum similarity: 0.60

### Week-aware retrieval

The pipeline detects explicit requests such as Week 2 or Week 11.

When a week is detected:

1. Identify the requested week.
2. Apply a ChromaDB metadata filter.
3. Retrieve chunks belonging to that week.
4. Return the retrieved content.

Current implementation detail:

Week-specific retrieval uses a similarity threshold of 0.0, whereas general retrieval uses the configured threshold of 0.60.

Therefore, week filtering guarantees a metadata restriction, not a high semantic similarity score.

## 9. Answer Generation

Location: `app/generation/answer_generator.py`

Provider: Google Gemini

Configuration:

| Parameter | Configuration |
|---|---|
| API key | `GEMINI_API_KEY` |
| Model variable | `GEMINI_MODEL` |
| Default model | `gemini-3.8-flash` |
| Temperature | 0.2 |

The generator combines retrieved chunks into a context and sends the context and question to Gemini.

### Grounding Rules

The generation prompt instructs the model to:

- Use only the retrieved context.
- Avoid outside knowledge and assumptions.
- Never invent facts or details.
- Respect week and topic metadata.
- Distinguish headings from supporting learning details.
- Identify missing information.
- Provide only information supported by the context.
- State when the uploaded documents do not provide enough information.

If no relevant chunks are retrieved, the application returns:

`I couldn't find relevant information in the uploaded documents.`

## 10. End-to-End Data Flow

### Document ingestion

1. User selects a document in Streamlit.
2. Streamlit sends the file to `/ingest`.
3. FastAPI validates the file.
4. The document loader extracts text.
5. SHA-256 identifies duplicate documents.
6. The chunker divides text into sections.
7. Sentence Transformers generates embeddings.
8. ChromaDB stores chunks, embeddings, and metadata.
9. FastAPI returns the ingestion result.

### Question answering

1. User submits a question through Streamlit.
2. Streamlit sends the question to `/ask`.
3. FastAPI validates the request.
4. The retrieval pipeline generates a query embedding.
5. ChromaDB searches for relevant chunks.
6. Retrieved context is passed to Gemini.
7. Gemini generates a context-grounded answer.
8. FastAPI returns the answer and source information.
9. Streamlit displays the response.

## 11. Testing Architecture

Testing framework: pytest

The project includes tests for:

- Document ingestion
- Duplicate detection
- Embedding generation
- Retrieval pipeline
- API endpoints
- Answer generation
- Retrieval evaluation
- Insufficient-context handling
- Week-specific behavior

Run the complete test suite:

```powershell
python -m pytest tests -v
```

## 12. Security and Data Management

- Gemini credentials are loaded from `.env`.
- `.env` must not be committed to Git.
- `.env.example` contains safe configuration placeholders.
- Uploaded documents are excluded from Git tracking.
- Persistent vector databases are excluded from Git tracking.
- Python cache files and virtual environments are excluded.
- API errors are logged internally without exposing exception details to clients.

## 13. Main Design Considerations

- Modular architecture separates ingestion, retrieval, generation, API, and frontend responsibilities.
- Persistent vector storage avoids rebuilding the knowledge base on every application restart.
- Metadata-aware retrieval supports structured documents such as weekly learning journals.
- Context-grounded generation reduces unsupported answers.
- Automated testing helps protect existing functionality during development.

---

**Project:** RAG Knowledge Assistant  
**Architecture:** Retrieval-Augmented Generation  
**Backend:** FastAPI  
**Frontend:** Streamlit  
**Vector Database:** ChromaDB  
**Embedding Model:** all-MiniLM-L6-v2  
**Generation Provider:** Google Gemini
