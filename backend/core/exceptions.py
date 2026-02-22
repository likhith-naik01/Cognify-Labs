from fastapi import FastAPI, HTTPException
from fastapi.responses import JSONResponse
from typing import Optional
from loguru import logger


class LearnMindException(HTTPException):
    """Base exception for LearnMind AI"""
    def __init__(self, status_code: int, detail: str):
        super().__init__(status_code=status_code, detail=detail)


class ValidationError(LearnMindException):
    """Validation error (422)"""
    def __init__(self, detail: str):
        super().__init__(status_code=422, detail=detail)


class SessionNotFound(LearnMindException):
    """Session not found (404)"""
    def __init__(self, detail: str = "Session not found"):
        super().__init__(status_code=404, detail=detail)


class AIServiceError(LearnMindException):
    """AI service error (503)"""
    def __init__(self, detail: str):
        super().__init__(status_code=503, detail=detail)


class FileTooLarge(LearnMindException):
    """File too large (413)"""
    def __init__(self, detail: str = "File too large"):
        super().__init__(status_code=413, detail=detail)


class TranscriptUnavailable(LearnMindException):
    """Transcript unavailable (400)"""
    def __init__(self, reason: str = "Transcript not available"):
        super().__init__(status_code=400, detail=reason)


class DatabaseError(LearnMindException):
    """Database error (500)"""
    def __init__(self, detail: str = "Database error"):
        super().__init__(status_code=500, detail=detail)


class InvalidInput(LearnMindException):
    """Invalid input (400)"""
    def __init__(self, detail: str):
        super().__init__(status_code=400, detail=detail)


def setup_exception_handlers(app: FastAPI):
    """
    Setup global exception handlers for the FastAPI application.
    """
    
    @app.exception_handler(LearnMindException)
    async def learnmind_exception_handler(request, exc: LearnMindException):
        logger.error(f"LearnMind exception: {exc.detail} (status: {exc.status_code})")
        return JSONResponse(
            status_code=exc.status_code,
            content={"error": exc.detail, "code": exc.status_code}
        )
    
    @app.exception_handler(HTTPException)
    async def http_exception_handler(request, exc: HTTPException):
        logger.error(f"HTTP exception: {exc.detail} (status: {exc.status_code})")
        return JSONResponse(
            status_code=exc.status_code,
            content={"error": exc.detail, "code": exc.status_code}
        )
    
    @app.exception_handler(Exception)
    async def general_exception_handler(request, exc: Exception):
        logger.error(f"Unexpected exception: {str(exc)}", exc_info=True)
        return JSONResponse(
            status_code=500,
            content={
                "error": "Internal server error",
                "code": 500
            }
        )
