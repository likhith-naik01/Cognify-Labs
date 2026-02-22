from pydantic import BaseModel, Field
from uuid import UUID
from datetime import datetime
from typing import Literal


class ChatMessage(BaseModel):
    id: UUID
    session_id: UUID
    role: Literal["user", "assistant"]
    content: str
    created_at: datetime
    
    class Config:
        from_attributes = True


class ChatRequest(BaseModel):
    session_id: UUID
    message: str


class ChatResponse(BaseModel):
    data: dict
    status: str = "ok"
