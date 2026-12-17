<<<<<<< HEAD
﻿# RAG Knowledge Assistant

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
=======
# RAG Knowledge Assistant

An AI-powered document question-answering application built using **Retrieval-Augmented Generation (RAG)**, Google Gemini, FastAPI, Streamlit, and ChromaDB.

Upload your documents, retrieve relevant information through semantic search, and generate context-grounded answers using Google Gemini.

## 🚀 Features

- **Document Upload:** Upload PDF, DOCX, and TXT documents.
- **Document Processing:** Extract text and split documents into meaningful chunks.
- **Semantic Search:** Retrieve relevant information using sentence-transformer embeddings.
- **Vector Database:** Store and search document embeddings using ChromaDB.
- **AI Answer Generation:** Generate answers using Google Gemini.
- **Source Attribution:** Display document sources with similarity scores.
- **Duplicate Detection:** Prevent duplicate document ingestion.
- **Week-Aware Retrieval:** Retrieve information based on weekly headings and topics when available.
- **REST API:** Backend services powered by FastAPI.
- **Interactive Interface:** Chat-based frontend built with Streamlit.

## 🛠️ Technology Stack

| Component | Technology |
|---|---|
| Programming Language | Python |
| Frontend | Streamlit |
| Backend | FastAPI |
| AI Model | Google Gemini |
| Embedding Model | all-MiniLM-L6-v2 |
| Vector Database | ChromaDB |
| Document Processing | PyPDF, python-docx |
| Testing | Pytest |

## 🏗️ Project Architecture

```text
rag-knowledge-assistant/
│
>>>>>>> origin/main
├── app/
│   ├── api/
│   │   ├── routes.py
│   │   └── schemas.py
<<<<<<< HEAD
│   ├── generation/
│   │   └── answer_generator.py
=======
│   │
│   ├── generation/
│   │   └── answer_generator.py
│   │
>>>>>>> origin/main
│   ├── ingestion/
│   │   ├── chunker.py
│   │   ├── document_loader.py
│   │   ├── embedding.py
│   │   └── embedding_model.py
<<<<<<< HEAD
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
=======
│   │
│   ├── retrieval/
│   │   ├── rag_pipeline.py
│   │   └── vector_store.py
│   │
│   └── main.py
│
├── frontend/
│   └── app.py
│
├── tests/
│
├── data/
│   └── documents/
│
├── vectorstore/
│
├── .env.example
├── .gitignore
├── ARCHITECTURE.md
>>>>>>> origin/main
├── requirements.txt
├── requirements-dev.txt
└── README.md
```

<<<<<<< HEAD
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
=======
## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd rag-knowledge-assistant
```

### 2. Create a virtual environment

```bash
>>>>>>> origin/main
python -m venv .venv
```

Activate it on Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

<<<<<<< HEAD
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
=======
### 3. Install dependencies

```bash
python -m pip install -r requirements-dev.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root using `.env.example` as a template.

```env
GEMINI_API_KEY=your_gemini_api_key_here
GEMINI_MODEL=gemini-3.8-flash
```

Obtain your API key from [Google AI Studio](https://aistudio.google.com/apikey).

**Security:** Never upload `.env` or expose your API key on GitHub.

### 5. Run the FastAPI backend

```bash
uvicorn app.main:app --reload
```

Backend:
>>>>>>> origin/main

```text
http://127.0.0.1:8000
```

<<<<<<< HEAD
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
=======
API documentation:

```text
http://127.0.0.1:8000/docs
```

### 6. Run the Streamlit frontend

Open another PowerShell terminal, activate the virtual environment, and run:

```bash
streamlit run frontend/app.py
```

The application will open in your browser.

## 🔄 How It Works

1. **Document Upload:** The user uploads a PDF, DOCX, or TXT file.
2. **Text Extraction:** The ingestion pipeline extracts document content.
3. **Chunking:** Extracted text is divided into smaller chunks.
4. **Embedding Generation:** Sentence Transformers converts chunks into numerical embeddings.
5. **Vector Storage:** ChromaDB stores embeddings and associated metadata.
6. **Semantic Retrieval:** Relevant chunks are retrieved based on the user's question.
7. **Answer Generation:** Google Gemini generates an answer using retrieved context.
8. **Source Attribution:** The application displays the supporting document sources.

## 🧪 Testing

Run the automated test suite:

```bash
python -m pytest tests -v
```

Check Python compilation:

```bash
python -m compileall -q app frontend tests
```

**Latest test result:** 12 tests passed.

## 🔐 Security and Data Handling

- API credentials are stored in environment variables.
- `.env` is excluded from Git tracking.
- Uploaded documents and vector database files are excluded from Git tracking.
- API errors are logged internally without exposing sensitive exception details to clients.

## 📚 Documentation

- [ARCHITECTURE.md](ARCHITECTURE.md) – System architecture and component details.
- [requirements.txt](requirements.txt) – Application dependencies.
- [requirements-dev.txt](requirements-dev.txt) – Development and testing dependencies.

## 🎯 Project Objective

The objective is to develop an intelligent knowledge assistant that allows users to interact with their own documents through natural-language questions.

By combining semantic retrieval with generative AI, the application aims to provide relevant, context-grounded answers while identifying the source documents used.

## 👨‍💻 Author

**Your Name**

GitHub: [Your GitHub Profile](https://github.com/your-username)

---

⭐ If you find this project useful, consider giving the repository a star.
>>>>>>> origin/main
