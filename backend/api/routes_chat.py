from fastapi import APIRouter, HTTPException, Query, status
from fastapi.responses import StreamingResponse
from uuid import UUID
from pydantic import BaseModel, Field
from typing import List, Dict, Any
from loguru import logger

from services import chat_service
from core.exceptions import SessionNotFound, ValidationError, DatabaseError
from db import postgres

router = APIRouter()


class ChatRequest(BaseModel):
    """Request to chat with AI tutor"""
    session_id: UUID
    message: str = Field(..., min_length=1, max_length=2000)


class ChatMessageResponse(BaseModel):
    """Chat message response"""
    id: str
    session_id: str
    role: str
    content: str
    created_at: str


@router.get("/history/{session_id}", status_code=200)
async def get_chat_history(
    session_id: UUID,
    limit: int = Query(50, ge=1, le=100)
):
    """
    Get chat history for a session.
    
    Returns all messages in chronological order (oldest first).
    Supports limiting number of recent messages.
    """
    try:
        logger.info(f"Fetching chat history for session {session_id}")
        
        # Verify session exists
        session = await postgres.get_session(session_id)
        if not session:
            raise SessionNotFound(f"Session {session_id} not found")
        
        # Get messages
        messages = await chat_service.get_history(session_id)
        
        # Apply limit (return most recent N messages)
        if len(messages) > limit:
            messages = messages[-limit:]
        
        return {
            "data": messages,
            "status": "success",
            "count": len(messages)
        }
    except SessionNotFound as e:
        logger.warning(f"Session not found: {str(e)}")
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        logger.error(f"Error fetching chat history: {str(e)}")
        raise HTTPException(status_code=500, detail="Internal server error")


@router.post("/message", status_code=200)
async def send_message(request: ChatRequest):
    """
    Send message to AI tutor and receive streaming response.
    
    Process:
    1. Verify session exists
    2. Stream word-by-word response via Server-Sent Events
    3. Use RAG to retrieve relevant document context
    4. GPT-4.1 generates response using context
    5. Save both user message and assistant response
    6. Return response as SSE stream
    
    Response format: Server-Sent Events stream
    Each word is sent separately for real-time display
    Connection stays open until response completes
    
    Frontend should connect with:
    const eventSource = new EventSource('/api/v1/chat/message')
    And read events as they arrive
    """
    try:
        logger.info(f"Chat message from session {request.session_id}")
        
        # Verify session exists
        session = await postgres.get_session(request.session_id)
        if not session:
            raise SessionNotFound(f"Session {request.session_id} not found")
        
        if not session.get("chunk_count") or session.get("chunk_count") == 0:
            raise ValidationError("Session has no documents. Upload content first.")
        
        # Validate message
        if not request.message or len(request.message.strip()) == 0:
            raise ValidationError("Message cannot be empty")
        
        logger.info(f"Processing message: {request.message[:100]}...")
        
        # Save user message first
        await chat_service.save_message(
            request.session_id,
            "user",
            request.message
        )
        
        # Stream response generator
        async def event_stream_generator():
            try:
                # Stream response from AI
                async for word in chat_service.stream_response(
                    request.session_id,
                    request.message
                ):
                    # Format as Server-Sent Event
                    yield f"data: {word}\n\n"
                
                # Send completion signal
                yield "data: [DONE]\n\n"
                logger.info(f"Chat streaming completed for session {request.session_id}")
                
            except Exception as e:
                logger.error(f"Error during streaming: {str(e)}")
                yield f"data: [ERROR] {str(e)}\n\n"
        
        return StreamingResponse(
            event_stream_generator(),
            media_type="text/event-stream",
            headers={
                "Cache-Control": "no-cache",
                "Connection": "keep-alive",
                "X-Accel-Buffering": "no"  # Disable Nginx buffering
            }
        )
        
    except SessionNotFound as e:
        logger.warning(f"Session not found: {str(e)}")
        raise HTTPException(status_code=404, detail=str(e))
    except ValidationError as e:
        logger.warning(f"Validation error: {str(e)}")
        raise HTTPException(status_code=422, detail=str(e))
    except DatabaseError as e:
        logger.error(f"Database error: {str(e)}")
        raise HTTPException(status_code=500, detail="Database operation failed")
    except Exception as e:
        logger.error(f"Error in chat endpoint: {str(e)}")
        raise HTTPException(status_code=500, detail="Internal server error")


@router.post("/clear/{session_id}", status_code=204)
async def clear_chat_history(session_id: UUID):
    """
    Clear all chat messages for a session.
    
    This removes the conversation history but keeps the session and documents.
    """
    try:
        logger.info(f"Clearing chat history for session {session_id}")
        
        # Verify session exists
        session = await postgres.get_session(session_id)
        if not session:
            raise SessionNotFound(f"Session {session_id} not found")
        
        # Clear history
        await chat_service.clear_history(session_id)
        
        logger.info(f"Chat history cleared for session {session_id}")
        return None
        
    except SessionNotFound as e:
        logger.warning(f"Session not found: {str(e)}")
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        logger.error(f"Error clearing chat history: {str(e)}")
        raise HTTPException(status_code=500, detail="Internal server error")
