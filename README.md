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
├── app/
│   ├── api/
│   │   ├── routes.py
│   │   └── schemas.py
│   │
│   ├── generation/
│   │   └── answer_generator.py
│   │
│   ├── ingestion/
│   │   ├── chunker.py
│   │   ├── document_loader.py
│   │   ├── embedding.py
│   │   └── embedding_model.py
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
├── requirements.txt
├── requirements-dev.txt
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd rag-knowledge-assistant
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it on Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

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

```text
http://127.0.0.1:8000
```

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
