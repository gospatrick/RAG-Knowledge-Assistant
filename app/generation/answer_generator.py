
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
        Answer the question using only the provided context.

        If the answer is not present in the context,
        clearly say that the documents do not contain
        enough information.

        Do not invent facts.

        CONTEXT:
        {context}

        QUESTION:
        {question}
        """

        response = self.client.models.generate_content(
            model=self.model,
            contents=prompt,
            config=types.GenerateContentConfig(
                temperature=0.2
            )
        )

        return response.text or "No answer was generated."
