import uuid
from typing import Dict, Any

from db import postgres


async def create(source_type: str, source_url: str, title: str = "") -> str:
    """Create a new session"""
    session_id = str(uuid.uuid4())
    await postgres.create_session(session_id, source_type, source_url, title)
    return session_id


async def get(session_id: str) -> Dict[str, Any]:
    """Get session by ID"""
    return await postgres.get_session(session_id)


async def update_status(session_id: str, status: str) -> None:
    """Update session status"""
    await postgres.update_session_status(session_id, status)


async def list_all() -> list:
    """List all sessions"""
    return await postgres.list_sessions()
