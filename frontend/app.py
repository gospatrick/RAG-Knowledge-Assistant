
import os

import requests
import streamlit as st


API_URL = os.getenv("RAG_API_URL", "http://127.0.0.1:8000")

st.set_page_config(
    page_title="RAG Knowledge Assistant",
    page_icon="📚",
    layout="wide",
)

# Page header
st.title("📚 RAG Knowledge Assistant")
st.caption("Ask questions and get answers from your uploaded documents.")

# Session state
if "messages" not in st.session_state:
    st.session_state.messages = []

# Sidebar: document upload
with st.sidebar:
    st.header("📄 Knowledge Base")

    uploaded_file = st.file_uploader(
        "Upload a document",
        type=["pdf", "txt", "docx"],
    )

    if st.button("Ingest Document", disabled=uploaded_file is None):
        try:
            with st.spinner("Processing document..."):
                response = requests.post(
                    f"{API_URL}/ingest",
                    files={
                        "file": (
                            uploaded_file.name,
                            uploaded_file.getvalue(),
                            uploaded_file.type,
                        )
                    },
                    timeout=120,
                )

            if response.ok:
                result = response.json()

                st.write(f"**Filename:** {result.get('filename')}")

                if result.get("duplicate"):
                    st.info("This document is already in the knowledge base.")
                    st.write("**New chunks stored:** 0")
                else:
                    st.success("Document ingested successfully!")
                    st.write(
                        f"**Chunks stored:** {result.get('chunks_created', 0)}"
                    )
            else:
                st.error(f"Upload failed: {response.text}")

        except requests.RequestException as error:
            st.error(f"Could not connect to the backend: {error}")

    st.divider()
    st.caption("Supported formats: PDF, TXT, DOCX")
    st.caption(f"Backend: {API_URL}")

    if st.button("Clear Chat"):
        st.session_state.messages = []
        st.rerun()

# Display previous messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

        if message.get("sources"):
            with st.expander("View sources"):
                for source in message["sources"]:
                    st.write(f"📄 {source}")

# Ask a question
question = st.chat_input("Ask something about your documents...")

if question:
    st.session_state.messages.append(
        {"role": "user", "content": question}
    )

    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):
        try:
            with st.spinner("Searching documents and generating an answer..."):
                response = requests.post(
                    f"{API_URL}/ask",
                    json={
                        "question": question,
                        "top_k": 3,
                    },
                    timeout=120,
                )

            if response.ok:
                result = response.json()
                answer = result.get("answer", "No answer returned.")
                sources = [
                    source.get("filename", "Unknown source")
                    for source in result.get("sources", [])
                ]

                st.markdown(answer)

                if sources:
                    with st.expander("View sources"):
                        for source in sources:
                            st.write(f"📄 {source}")

                st.session_state.messages.append(
                    {
                        "role": "assistant",
                        "content": answer,
                        "sources": sources,
                    }
                )

            else:
                error_message = f"Backend error: {response.text}"
                st.error(error_message)

                st.session_state.messages.append(
                    {
                        "role": "assistant",
                        "content": error_message,
                    }
                )

        except requests.RequestException as error:
            error_message = f"Could not connect to FastAPI: {error}"
            st.error(error_message)

            st.session_state.messages.append(
                {
                    "role": "assistant",
                    "content": error_message,
                }
            )
