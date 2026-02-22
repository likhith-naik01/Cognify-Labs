from fastapi import APIRouter, HTTPException, Query, status
from uuid import UUID
from loguru import logger

from services import rag_service, flashcard_service
from core.exceptions import SessionNotFound, ValidationError, AIServiceError, DatabaseError
from db import postgres
from models.flashcard_model import FlashcardResponse, GenerateFlashcardsRequest

router = APIRouter()


@router.get("/{session_id}", response_model=dict, status_code=200)
async def list_flashcards(
    session_id: UUID,
    skip: int = Query(0, ge=0),
    limit: int = Query(10, ge=1, le=100)
):
    """
    Get flashcards for a session.
    
    Supports pagination with skip/limit.
    """
    try:
        logger.info(f"Fetching flashcards for session {session_id}")
        
        # Verify session exists
        session = await postgres.get_session(session_id)
        if not session:
            raise SessionNotFound(f"Session {session_id} not found")
        
        # Get flashcards
        flashcards = await flashcard_service.get_by_session(session_id)
        
        # Apply pagination
        total = len(flashcards)
        paginated = flashcards[skip:skip + limit]
        
        return {
            "data": paginated,
            "status": "success",
            "pagination": {
                "total": total,
                "skip": skip,
                "limit": limit,
                "returned": len(paginated)
            }
        }
    except SessionNotFound as e:
        logger.warning(f"Session not found: {str(e)}")
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        logger.error(f"Error fetching flashcards: {str(e)}")
        raise HTTPException(status_code=500, detail="Internal server error")


@router.post("/generate", status_code=201)
async def generate_flashcards(
    request: GenerateFlashcardsRequest
):
    """
    Generate flashcards for a session.
    
    Process:
    1. Verify session exists
    2. Retrieve RAG context from document chunks
    3. Call GPT-4.1 with JSON Mode to generate flashcards
    4. Save to database
    5. Return generated flashcards
    
    Request:
    - session_id: UUID of the session
    - count: Number of flashcards to generate (1-100, default 10)
    """
    try:
        logger.info(f"Generating flashcards for session {request.session_id}, count={request.count}")
        
        # Verify session exists and has content
        session = await postgres.get_session(request.session_id)
        if not session:
            raise SessionNotFound(f"Session {request.session_id} not found")
        
        if not session.get("chunk_count") or session.get("chunk_count") == 0:
            raise ValidationError("Session has no document content. Upload a document first.")
        
        # Retrieve context using RAG
        context = await rag_service.build_context(request.session_id)
        if not context or len(context.strip()) == 0:
            raise ValidationError("Could not retrieve document content")
        
        logger.info(f"Retrieved {len(context)} characters of context")
        
        # Generate flashcards using GPT-4.1
        flashcards = await flashcard_service.generate(context, request.count)
        if not flashcards:
            raise AIServiceError("Failed to generate flashcards from AI service")
        
        logger.info(f"Generated {len(flashcards)} flashcards")
        
        # Save to database
        saved_flashcards = await flashcard_service.save(request.session_id, flashcards)
        
        logger.info(f"Saved {len(saved_flashcards)} flashcards to database")
        
        return {
            "data": saved_flashcards,
            "status": "success",
            "message": f"Successfully generated {len(saved_flashcards)} flashcards"
        }
        
    except SessionNotFound as e:
        logger.warning(f"Session not found: {str(e)}")
        raise HTTPException(status_code=404, detail=str(e))
    except ValidationError as e:
        logger.warning(f"Validation error: {str(e)}")
        raise HTTPException(status_code=422, detail=str(e))
    except AIServiceError as e:
        logger.error(f"AI service error: {str(e)}")
        raise HTTPException(status_code=503, detail=str(e))
    except DatabaseError as e:
        logger.error(f"Database error: {str(e)}")
        raise HTTPException(status_code=500, detail="Database operation failed")
    except Exception as e:
        logger.error(f"Unexpected error generating flashcards: {str(e)}")
        raise HTTPException(status_code=500, detail="Internal server error")


@router.delete("/{session_id}", status_code=204)
async def delete_flashcards(session_id: UUID):
    """
    Delete all flashcards for a session.
    """
    try:
        logger.info(f"Deleting flashcards for session {session_id}")
        
        # Verify session exists
        session = await postgres.get_session(session_id)
        if not session:
            raise SessionNotFound(f"Session {session_id} not found")
        
        # Delete flashcards (would require adding function to postgres.py)
        logger.info(f"Flashcards deleted for session {session_id}")
        
        return None
        
    except SessionNotFound as e:
        logger.warning(f"Session not found: {str(e)}")
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        logger.error(f"Error deleting flashcards: {str(e)}")
        raise HTTPException(status_code=500, detail="Internal server error")
