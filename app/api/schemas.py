from pydantic import BaseModel, Field


class QuestionRequest(BaseModel):
    question: str = Field(
        min_length=1,
        max_length=5000
    )
    top_k: int = Field(default=3, ge=1, le=10)


class SourceResponse(BaseModel):
    filename: str


class AnswerResponse(BaseModel):
    question: str
    answer: str
    sources: list[SourceResponse]
from pydantic import BaseModel, Field


class QuestionRequest(BaseModel):
    question: str = Field(
        min_length=1,
        max_length=5000
    )
    top_k: int = Field(default=3, ge=1, le=10)


class SourceResponse(BaseModel):
    filename: str
    similarity: float


class AnswerResponse(BaseModel):
    question: str
    answer: str
    sources: list[SourceResponse]
