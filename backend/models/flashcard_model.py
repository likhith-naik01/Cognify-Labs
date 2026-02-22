from pydantic import BaseModel, Field
from uuid import UUID
from datetime import datetime


class FlashcardBase(BaseModel):
    question: str
    answer: str
    topic: str = ""


class FlashcardCreate(FlashcardBase):
    session_id: UUID


class Flashcard(FlashcardBase):
    id: UUID
    session_id: UUID
    created_at: datetime
    
    class Config:
        from_attributes = True


class FlashcardResponse(BaseModel):
    data: list[Flashcard]
    status: str = "ok"


class GenerateFlashcardsRequest(BaseModel):
    session_id: UUID
    count: int | None = None
