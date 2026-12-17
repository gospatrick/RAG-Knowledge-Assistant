
import os
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()


class AnswerGenerator:

    def __init__(self):
        api_key = os.getenv("GEMINI_API_KEY")

        if not api_key:
            raise ValueError("GEMINI_API_KEY is missing from .env")

        self.model = os.getenv(
            "GEMINI_MODEL",
            "gemini-3.8-flash"
        )

        self.client = genai.Client(api_key=api_key)

    def generate_answer(self, question: str, retrieved_chunks: list):

        if not retrieved_chunks:
            return "I couldn't find relevant information in the uploaded documents."

        context = "\n\n".join(
            chunk["content"] for chunk in retrieved_chunks
        )


        prompt = f"""
You are a document-based RAG knowledge assistant.

STRICT ANSWERING RULES:

1. Answer using only the information provided in CONTEXT.
2. Never use outside knowledge or assumptions.
3. Never invent facts, figures, dates, names, activities or explanations.
4. Pay attention to section metadata such as week and topic.
5. When asked about a specific week, answer only from that week's content.
6. Distinguish between a topic heading and actual learning details.
7. If a topic is listed without supporting details, clearly state
   that the document lists the topic but provides no further details.
8. If the context partially answers the question, provide only
   the supported information.
9. Clearly identify missing information.
10. If the context does not answer the question, state that the
    uploaded documents do not provide enough information.
11. Keep the answer clear, relevant and concise.

CONTEXT:
{context}

QUESTION:
{question}

ANSWER:
"""


        response = self.client.models.generate_content(
            model=self.model,
            contents=prompt,
            config=types.GenerateContentConfig(
                temperature=0.2
            )
        )

        return response.text or "No answer was generated."
