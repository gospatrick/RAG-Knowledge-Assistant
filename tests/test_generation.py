from types import SimpleNamespace

import app.generation.answer_generator as generation_module
from app.generation.answer_generator import AnswerGenerator


def test_generate_answer_uses_retrieved_context(monkeypatch):
    expected_answer = "Machine learning is a branch of artificial intelligence."

    class FakeModels:
        def generate_content(self, **kwargs):
            assert kwargs["model"] == "gemini-3.8-flash"
            assert "artificial intelligence" in kwargs["contents"]
            return SimpleNamespace(text=expected_answer)

    fake_client = SimpleNamespace(models=FakeModels())

    monkeypatch.setattr(
        generation_module.genai,
        "Client",
        lambda api_key: fake_client
    )

    generator = AnswerGenerator()

    retrieved_chunks = [
        {
            "content": "Machine learning is a branch of artificial intelligence.",
            "metadata": {"filename": "sample.txt"}
        }
    ]

    answer = generator.generate_answer(
        "What is machine learning?",
        retrieved_chunks
    )

    assert answer == expected_answer


def test_generate_answer_when_no_context():
    generator = object.__new__(AnswerGenerator)

    answer = generator.generate_answer(
        "What is machine learning?",
        []
    )

    assert answer == (
        "I couldn't find relevant information in the uploaded documents."
    )

def test_week_12_missing_details_are_not_invented(monkeypatch):
    captured_prompt = {}

    class FakeModels:
        def generate_content(self, **kwargs):
            captured_prompt["contents"] = kwargs["contents"]

            return SimpleNamespace(
                text=(
                    "Week 12 lists MUP Development, "
                    "but no activity details are provided."
                )
            )

    fake_client = SimpleNamespace(models=FakeModels())

    monkeypatch.setattr(
        generation_module.genai,
        "Client",
        lambda api_key: fake_client
    )

    generator = AnswerGenerator()

    retrieved_chunks = [
        {
            "content": (
                "Week 12\n"
                "MUP Development\n"
                "No activity details were provided."
            ),
            "metadata": {
                "filename": "learning_journal.docx",
                "week": "Week 12",
                "topic": "MUP Development"
            }
        }
    ]

    answer = generator.generate_answer(
        "What information is available for Week 12?",
        retrieved_chunks
    )

    assert "MUP Development" in answer
    assert "no activity details" in answer.lower()

    prompt = captured_prompt["contents"]

    assert "topic heading" in prompt.lower()
    assert "Never invent" in prompt
