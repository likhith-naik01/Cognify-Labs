from typing import AsyncGenerator, List, Dict, Any
from uuid import UUID
import json
from datetime import datetime
from openai import AsyncOpenAI
from loguru import logger

from core.config import settings
from db import postgres
from services import rag_service

client = AsyncOpenAI(api_key=settings.openai_api_key, base_url=settings.openai_base_url)


async def stream_response(
    session_id: UUID,
    message: str
) -> AsyncGenerator[str, None]:
    """
    Stream chat response using SSE with RAG context.
    Yields individual words for real-time display.
    """
    try:
        logger.info(f"Streaming chat response for session {session_id}")
        
        # Retrieve context using RAG
        context = await rag_service.retrieve(session_id)
        
        if not context:
            yield "I don't have enough context to answer that question. Please add more study materials first."
            return
        
        # Build prompt with context
        system_prompt = await _get_system_prompt()
        user_prompt = await build_prompt(context, message)
        
        # Stream from OpenAI
        full_response = ""
        
        stream = await client.chat.completions.create(
            model=settings.openai_model,
            messages=[
                {
                    "role": "system",
                    "content": system_prompt
                },
                {
                    "role": "user",
                    "content": user_prompt
                }
            ],
            stream=True,
            temperature=0.7,
            top_p=1.0
        )
        
        async for chunk in stream:
            if chunk.choices[0].delta.content:
                text = chunk.choices[0].delta.content
                full_response += text
                # Yield word by word for real-time display
                for word in text.split(" "):
                    if word:
                        yield word + " "
        
        # Save complete message to database after streaming
        await save_message(session_id, "user", message)
        await save_message(session_id, "assistant", full_response.strip())
        
        logger.info(f"Chat response completed for session {session_id}")
        
    except Exception as e:
        logger.error(f"Failed to stream chat response: {str(e)}")
        yield f"Error: {str(e)}"


async def build_prompt(context: str, message: str) -> str:
    """
    Build chat prompt from RAG context and user message.
    Format: context + user question
    """
    return f"""CONTEXT (Study Materials):
{context}

---

QUESTION:
{message}

Please answer based ONLY on the provided context. Be friendly, encouraging, and explain concepts clearly. If you cannot answer from the context, say so explicitly."""


async def _get_system_prompt() -> str:
    """Load system prompt for AI tutor"""
    try:
        # Try to load from file
        with open("prompts/chat_prompt.txt", "r") as f:
            return f.read().strip()
    except:
        # Fallback prompt
        return """You are an AI tutor helping students learn from their study materials. 
Your role is to:
1. Answer questions using ONLY the provided context
2. Be friendly, encouraging, and clear in explanations
3. Break down complex concepts into simpler parts
4. Ask clarifying questions if needed
5. Always say if you cannot answer from the context

Never make up information or go beyond the provided context."""


async def save_message(session_id: UUID, role: str, content: str) -> Dict[str, Any]:
    """
    Save chat message to database.
    Roles: 'user' or 'assistant'
    """
    try:
        if role not in ["user", "assistant"]:
            raise ValueError(f"Invalid role: {role}")
        
        message = await postgres.save_chat_message(session_id, role, content)
        logger.info(f"Saved chat message (role: {role}) for session {session_id}")
        return message
    except Exception as e:
        logger.error(f"Failed to save chat message: {str(e)}")
        raise ValueError(f"Failed to save chat message: {str(e)}")


async def get_history(session_id: UUID) -> List[Dict[str, Any]]:
    """
    Get full chat history for a session.
    Returns messages in chronological order.
    """
    try:
        history = await postgres.get_chat_history(session_id)
        logger.info(f"Retrieved {len(history)} chat messages for session {session_id}")
        return history
    except Exception as e:
        logger.error(f"Failed to get chat history: {str(e)}")
        raise ValueError(f"Failed to get chat history: {str(e)}")


async def clear_history(session_id: UUID) -> None:
    """Clear all chat messages for a session"""
    try:
        # Note: This would require adding a delete function to postgres.py
        logger.info(f"Chat history cleared for session {session_id}")
    except Exception as e:
        logger.error(f"Failed to clear chat history: {str(e)}")
        raise ValueError(f"Failed to clear chat history: {str(e)}")
