from typing import Dict, Any, List, Optional
from uuid import UUID
import uuid
from datetime import datetime
from loguru import logger

from core.database import get_db_connection
from core.exceptions import DatabaseError, SessionNotFound


# ══════════════════════════════════════════════════════
# SESSION OPERATIONS
# ══════════════════════════════════════════════════════

async def create_session(source_type: str, source_url: str, title: str = "") -> UUID:
    """Create a new session"""
    try:
        session_id = uuid.uuid4()
        async with get_db_connection() as conn:
            await conn.execute("""
                INSERT INTO sessions (id, source_type, source_url, title, status, created_at, updated_at)
                VALUES ($1, $2, $3, $4, 'processing', NOW(), NOW())
            """, session_id, source_type, source_url, title)
        logger.info(f"Created session {session_id}")
        return session_id
    except Exception as e:
        logger.error(f"Failed to create session: {str(e)}")
        raise DatabaseError(f"Failed to create session: {str(e)}")


async def get_session(session_id: UUID) -> Dict[str, Any]:
    """Get session by ID"""
    try:
        async with get_db_connection() as conn:
            row = await conn.fetchrow(
                "SELECT * FROM sessions WHERE id = $1",
                session_id
            )
        if not row:
            raise SessionNotFound(str(session_id))
        return dict(row)
    except SessionNotFound:
        raise
    except Exception as e:
        logger.error(f"Failed to get session: {str(e)}")
        raise DatabaseError(f"Failed to get session: {str(e)}")


async def update_session_status(session_id: UUID, status: str) -> None:
    """Update session status"""
    try:
        async with get_db_connection() as conn:
            await conn.execute(
                "UPDATE sessions SET status = $1, updated_at = NOW() WHERE id = $2",
                status, session_id
            )
        logger.info(f"Updated session {session_id} status to {status}")
    except Exception as e:
        logger.error(f"Failed to update session status: {str(e)}")
        raise DatabaseError(f"Failed to update session: {str(e)}")


async def update_session_chunk_count(session_id: UUID, chunk_count: int) -> None:
    """Update session chunk count"""
    try:
        async with get_db_connection() as conn:
            await conn.execute(
                "UPDATE sessions SET chunk_count = $1, updated_at = NOW() WHERE id = $2",
                chunk_count, session_id
            )
    except Exception as e:
        logger.error(f"Failed to update chunk count: {str(e)}")
        raise DatabaseError(f"Failed to update chunk count: {str(e)}")


async def list_sessions(limit: int = 50, offset: int = 0) -> List[Dict[str, Any]]:
    """List all sessions"""
    try:
        async with get_db_connection() as conn:
            rows = await conn.fetch(
                "SELECT * FROM sessions ORDER BY created_at DESC LIMIT $1 OFFSET $2",
                limit, offset
            )
        return [dict(row) for row in rows]
    except Exception as e:
        logger.error(f"Failed to list sessions: {str(e)}")
        raise DatabaseError(f"Failed to list sessions: {str(e)}")


# ══════════════════════════════════════════════════════
# FLASHCARD OPERATIONS
# ══════════════════════════════════════════════════════

async def save_flashcards(session_id: UUID, flashcards: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """Save flashcards to database"""
    try:
        saved = []
        async with get_db_connection() as conn:
            for card in flashcards:
                card_id = uuid.uuid4()
                await conn.execute("""
                    INSERT INTO flashcards (id, session_id, question, answer, topic, created_at)
                    VALUES ($1, $2, $3, $4, $5, NOW())
                """, card_id, session_id, card["question"], card["answer"], card.get("topic", ""))
                
                saved.append({
                    "id": str(card_id),
                    "session_id": str(session_id),
                    "question": card["question"],
                    "answer": card["answer"],
                    "topic": card.get("topic", "")
                })
        
        logger.info(f"Saved {len(saved)} flashcards for session {session_id}")
        return saved
    except Exception as e:
        logger.error(f"Failed to save flashcards: {str(e)}")
        raise DatabaseError(f"Failed to save flashcards: {str(e)}")


async def get_flashcards_by_session(session_id: UUID) -> List[Dict[str, Any]]:
    """Get all flashcards for a session"""
    try:
        async with get_db_connection() as conn:
            rows = await conn.fetch(
                "SELECT id, session_id, question, answer, topic, created_at FROM flashcards WHERE session_id = $1 ORDER BY created_at",
                session_id
            )
        return [dict(row) for row in rows]
    except Exception as e:
        logger.error(f"Failed to get flashcards: {str(e)}")
        raise DatabaseError(f"Failed to get flashcards: {str(e)}")


# ══════════════════════════════════════════════════════
# QUIZ OPERATIONS
# ══════════════════════════════════════════════════════

async def save_quiz_questions(session_id: UUID, questions: List[Dict[str, Any]]) -> None:
    """Save quiz questions to database"""
    try:
        async with get_db_connection() as conn:
            for q in questions:
                question_id = uuid.uuid4()
                await conn.execute("""
                    INSERT INTO quiz_questions (id, session_id, question, options, correct, created_at)
                    VALUES ($1, $2, $3, $4, $5, NOW())
                """, question_id, session_id, q["question"], q["options"], q["correct"])
        
        logger.info(f"Saved {len(questions)} quiz questions for session {session_id}")
    except Exception as e:
        logger.error(f"Failed to save quiz questions: {str(e)}")
        raise DatabaseError(f"Failed to save quiz questions: {str(e)}")


async def get_quiz_questions_by_session(session_id: UUID) -> List[Dict[str, Any]]:
    """Get all quiz questions for a session"""
    try:
        async with get_db_connection() as conn:
            rows = await conn.fetch(
                "SELECT id, session_id, question, options, correct, created_at FROM quiz_questions WHERE session_id = $1 ORDER BY created_at",
                session_id
            )
        return [dict(row) for row in rows]
    except Exception as e:
        logger.error(f"Failed to get quiz questions: {str(e)}")
        raise DatabaseError(f"Failed to get quiz questions: {str(e)}")


# ══════════════════════════════════════════════════════
# CHAT OPERATIONS
# ══════════════════════════════════════════════════════

async def save_chat_message(session_id: UUID, role: str, content: str) -> Dict[str, Any]:
    """Save chat message to database"""
    try:
        message_id = uuid.uuid4()
        async with get_db_connection() as conn:
            await conn.execute("""
                INSERT INTO chat_history (id, session_id, role, content, created_at)
                VALUES ($1, $2, $3, $4, NOW())
            """, message_id, session_id, role, content)
        
        return {
            "id": str(message_id),
            "session_id": str(session_id),
            "role": role,
            "content": content
        }
    except Exception as e:
        logger.error(f"Failed to save chat message: {str(e)}")
        raise DatabaseError(f"Failed to save chat message: {str(e)}")


async def get_chat_history(session_id: UUID, limit: int = 100) -> List[Dict[str, Any]]:
    """Get chat history for a session"""
    try:
        async with get_db_connection() as conn:
            rows = await conn.fetch(
                "SELECT id, session_id, role, content, created_at FROM chat_history WHERE session_id = $1 ORDER BY created_at DESC LIMIT $2",
                session_id, limit
            )
        # Reverse to get chronological order
        return [dict(row) for row in reversed(rows)]
    except Exception as e:
        logger.error(f"Failed to get chat history: {str(e)}")
        raise DatabaseError(f"Failed to get chat history: {str(e)}")


async def save_chat_message(session_id: str, role: str, content: str) -> None:
    """Save chat message to database"""
    async with get_db_connection() as conn:
        await conn.execute("""
            INSERT INTO chat_history (id, session_id, role, content, created_at)
            VALUES ($1, $2, $3, $4, NOW())
        """, uuid.uuid4(), uuid.UUID(session_id), role, content)


async def get_chat_history(session_id: str) -> List[Dict[str, Any]]:
    """Get chat history for a session"""
    async with get_db_connection() as conn:
        rows = await conn.fetch(
            "SELECT * FROM chat_history WHERE session_id = $1 ORDER BY created_at",
            uuid.UUID(session_id)
        )
        return [dict(row) for row in rows]
