from fastapi import APIRouter, HTTPException, Query, status
from uuid import UUID
from pydantic import BaseModel, Field
from typing import List, Dict, Any
from loguru import logger

from services import rag_service, quiz_service
from core.exceptions import SessionNotFound, ValidationError, AIServiceError, DatabaseError
from db import postgres

router = APIRouter()


class GenerateQuizRequest(BaseModel):
    """Request to generate quiz questions"""
    session_id: UUID
    count: int = Field(default=5, ge=1, le=20)


class SubmitQuizRequest(BaseModel):
    """Request to submit quiz answers for scoring"""
    session_id: UUID
    answers: List[Dict[str, Any]] = Field(
        ...,
        description="List of {question_id: UUID, selected_option: str} objects"
    )


class QuizQuestionResponse(BaseModel):
    """Quiz question WITHOUT correct answer (never sent to client)"""
    id: str
    question: str
    options: List[str]


@router.get("/{session_id}", status_code=200)
async def get_quiz(session_id: UUID):
    """
    Get quiz questions for a session (without correct answers).
    
    CRITICAL SECURITY: Correct answers are NEVER sent to the frontend.
    """
    try:
        logger.info(f"Fetching quiz for session {session_id}")
        
        # Verify session exists
        session = await postgres.get_session(session_id)
        if not session:
            raise SessionNotFound(f"Session {session_id} not found")
        
        # Get questions (without correct answers)
        questions = await quiz_service.get_by_session(session_id)
        
        return {
            "data": questions,
            "status": "success",
            "count": len(questions)
        }
    except SessionNotFound as e:
        logger.warning(f"Session not found: {str(e)}")
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        logger.error(f"Error fetching quiz: {str(e)}")
        raise HTTPException(status_code=500, detail="Internal server error")


@router.post("/generate", status_code=201)
async def generate_quiz(request: GenerateQuizRequest):
    """
    Generate quiz questions for a session.
    
    Process:
    1. Verify session exists and has content
    2. Retrieve RAG context from document chunks
    3. Call GPT-4.1 with JSON Mode to generate MCQ questions
    4. Each question has 4 options with one correct answer
    5. Save to database (with correct answers)
    6. Return questions WITHOUT correct answers or indices
    
    Response includes questions with shuffled options.
    CRITICAL: Correct answers are stored server-side only.
    """
    try:
        logger.info(f"Generating quiz for session {request.session_id}, count={request.count}")
        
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
        
        # Generate quiz questions using GPT-4.1
        questions = await quiz_service.generate(context, request.count)
        if not questions:
            raise AIServiceError("Failed to generate quiz from AI service")
        
        logger.info(f"Generated {len(questions)} quiz questions")
        
        # Shuffle options for display
        shuffled_questions = await quiz_service.shuffle_options(questions)
        
        # Save to database (WITH correct answers for server-side validation)
        saved_questions = await quiz_service.save(request.session_id, shuffled_questions)
        
        logger.info(f"Saved {len(saved_questions)} quiz questions to database")
        
        # Remove correct_index from response - NEVER send to client
        client_response = []
        for q in saved_questions:
            q_copy = q.copy()
            q_copy.pop("correct_index", None)
            client_response.append(q_copy)
        
        return {
            "data": client_response,
            "status": "success",
            "message": f"Successfully generated {len(client_response)} quiz questions"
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
        logger.error(f"Unexpected error generating quiz: {str(e)}")
        raise HTTPException(status_code=500, detail="Internal server error")


@router.post("/submit", status_code=200)
async def submit_quiz(request: SubmitQuizRequest):
    """
    Submit quiz answers for evaluation.
    
    Process:
    1. Receive user's selected options
    2. Retrieve STORED correct answers from database
    3. Compare each answer server-side
    4. Calculate score
    5. Return results with correct answers (now revealed)
    
    CRITICAL SECURITY: Answers are validated server-side, never trusted from client.
    
    Response:
    {
      "data": {
        "total_questions": 5,
        "correct_answers": 4,
        "score_percentage": 80.0,
        "results": [
          {
            "question_id": "...",
            "is_correct": true,
            "user_answer": "Option A",
            "correct_answer": "Option A"
          }
        ]
      },
      "status": "success"
    }
    """
    try:
        logger.info(f"Evaluating quiz for session {request.session_id}")
        
        # Verify session exists
        session = await postgres.get_session(request.session_id)
        if not session:
            raise SessionNotFound(f"Session {request.session_id} not found")
        
        # Validate request
        if not request.answers or len(request.answers) == 0:
            raise ValidationError("No answers submitted")
        
        # Calculate score server-side
        score_result = await quiz_service.calculate_score(
            request.session_id,
            request.answers
        )
        
        logger.info(f"Quiz evaluated: {score_result['correct_answers']}/{score_result['total_questions']}")
        
        return {
            "data": score_result,
            "status": "success",
            "message": f"Quiz completed: {score_result['correct_answers']}/{score_result['total_questions']} correct"
        }
        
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
        logger.error(f"Error evaluating quiz: {str(e)}")
        raise HTTPException(status_code=500, detail="Internal server error")
