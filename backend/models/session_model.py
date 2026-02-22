from pydantic import BaseModel, Field
from uuid import UUID
from datetime import datetime
from typing import Literal


class SessionBase(BaseModel):
    source_type: Literal["youtube", "pdf"]
    source_url: str
    title: str = ""


class SessionCreate(SessionBase):
    pass


class Session(SessionBase):
    id: UUID
    status: Literal["processing", "completed", "failed"] = "processing"
    chunk_count: int = 0
    created_at: datetime
    updated_at: datetime | None = None
    
    class Config:
        from_attributes = True


class SessionResponse(BaseModel):
    data: Session
    status: str = "ok"
