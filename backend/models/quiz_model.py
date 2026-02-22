from pydantic import BaseModel, Field
from uuid import UUID
from typing import List


class QuizQuestionBase(BaseModel):
    question: str
    options: List[str]


class QuizQuestion(QuizQuestionBase):
    id: UUID
    session_id: UUID
    correct: str = Field(exclude=True)
    
    class Config:
        from_attributes = True


class QuizQuestionResponse(BaseModel):
    id: UUID
    question: str
    options: List[str]


class GenerateQuizRequest(BaseModel):
    session_id: UUID
    count: int | None = None


class SubmitQuizRequest(BaseModel):
    session_id: UUID
    answers: dict[str, str]


class QuizResult(BaseModel):
    score: int
    total: int
    percentage: float
    answers: list[dict]


class QuizResultResponse(BaseModel):
    data: QuizResult
    status: str = "ok"
