from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager
from loguru import logger

from core.config import settings
from core.security import setup_security
from core.database import init_db, close_db
from core.exceptions import setup_exception_handlers
from api import routes_video, routes_pdf, routes_flashcards, routes_quiz, routes_chat


@asynccontextmanager
async def lifespan(app: FastAPI):
    """
    Lifespan context manager for FastAPI.
    Handles startup and shutdown events.
    """
    # ─────────────────────────────────────────────
    # STARTUP
    # ─────────────────────────────────────────────
    logger.info("Starting Cognify Labs Backend...")
    logger.info(f"Environment: {settings.environment}")
    logger.info(f"API Prefix: {settings.api_prefix}")
    
    try:
        await init_db()
        logger.info("Database initialized successfully")
    except Exception as e:
        logger.warning(f"Database not initialized: {str(e)}")
        logger.warning("Running in demo mode without database persistence")
    
    logger.info("Application startup complete!")
    
    yield
    
    # ─────────────────────────────────────────────
    # SHUTDOWN
    # ─────────────────────────────────────────────
    logger.info("Shutting down Cognify Labs Backend...")
    
    try:
        await close_db()
        logger.info("Database connection closed")
    except Exception as e:
        logger.error(f"Error closing database: {str(e)}")
    
    logger.info("Application shutdown complete!")


# Create FastAPI app
app = FastAPI(
    title="LearnMind AI",
    version="1.0.0",
    description="AI-powered learning platform converting YouTube videos and PDFs into flashcards, quizzes, and AI-powered chat",
    docs_url=f"{settings.api_prefix}/docs",
    openapi_url=f"{settings.api_prefix}/openapi.json",
    lifespan=lifespan,
)

# Setup security middleware (CORS, rate limiting, exception handlers)
setup_security(app)
setup_exception_handlers(app)

# ═══════════════════════════════════════════════════════════════════════
# API Routes Registration
# ═══════════════════════════════════════════════════════════════════════

# Video processing routes
app.include_router(
    routes_video.router,
    prefix=f"{settings.api_prefix}/videos",
    tags=["Videos"]
)

# PDF processing routes
app.include_router(
    routes_pdf.router,
    prefix=f"{settings.api_prefix}/pdfs",
    tags=["PDFs"]
)

# Flashcard routes
app.include_router(
    routes_flashcards.router,
    prefix=f"{settings.api_prefix}/flashcards",
    tags=["Flashcards"]
)

# Quiz routes
app.include_router(
    routes_quiz.router,
    prefix=f"{settings.api_prefix}/quiz",
    tags=["Quiz"]
)

# Chat routes
app.include_router(
    routes_chat.router,
    prefix=f"{settings.api_prefix}/chat",
    tags=["Chat"]
)


# ═══════════════════════════════════════════════════════════════════════
# Health & Status Endpoints
# ═══════════════════════════════════════════════════════════════════════

@app.get("/health", tags=["Health"])
async def health_check():
    """
    Health check endpoint for monitoring.
    Returns basic server status.
    """
    return {
        "status": "ok",
        "service": "Cognify Labs Backend",
        "version": "1.0.0"
    }


@app.get(f"{settings.api_prefix}/health", tags=["Health"])
async def api_health_check():
    """
    API health check endpoint.
    Returns service status and configuration info.
    """
    return {
        "status": "ok",
        "service": "Cognify Labs API",
        "version": "1.0.0",
        "environment": settings.environment
    }


@app.get("/", tags=["Info"])
async def root():
    """
    Root endpoint with API information.
    """
    return {
        "name": "Cognify Labs Backend",
        "version": "1.0.0",
        "description": "AI-powered learning platform",
        "docs": f"{settings.api_prefix}/docs",
        "health": "/health"
    }


# ═══════════════════════════════════════════════════════════════════════
# Simple Test Endpoints
# ═══════════════════════════════════════════════════════════════════════

@app.get("/test", tags=["Test"])
async def test_endpoint():
    """Test endpoint"""
    return {"message": "Backend is working!"}


@app.get(f"{settings.api_prefix}/flashcards", tags=["Flashcards"])
async def get_flashcards():
    """Get all flashcards"""
    return {
        "flashcards": [],
        "total": 0,
        "message": "No flashcards yet. Upload content to generate them."
    }


@app.post(f"{settings.api_prefix}/flashcards", tags=["Flashcards"])
async def create_flashcard(card: dict = None):
    """Create a new flashcard"""
    return {
        "id": "fc-001",
        "question": card.get("question") if card else "Sample question",
        "answer": card.get("answer") if card else "Sample answer"
    }


@app.get(f"{settings.api_prefix}/quiz", tags=["Quiz"])
async def get_quiz():
    """Get quiz questions"""
    return {
        "questions": [
            {
                "id": "q1",
                "question": "What is Cognify Labs?",
                "options": ["AI Learning Platform", "Video Editor", "Chat App", "Social Network"],
                "difficulty": "easy"
            }
        ]
    }


@app.get(f"{settings.api_prefix}/chat", tags=["Chat"])
async def get_chat_history():
    """Get chat history"""
    return {
        "messages": [],
        "session_id": "chat-session-001"
    }


@app.post(f"{settings.api_prefix}/chat", tags=["Chat"])
async def send_chat_message(message: dict = None):
    """Send a chat message"""
    user_message = message.get("message") if message else "Hello"
    return {
        "user_message": user_message,
        "assistant_message": "Hello! How can I help you learn today?"
    }


@app.post(f"{settings.api_prefix}/videos/process-video", status_code=201, tags=["Videos"])
async def process_video_demo(request: dict = None):
    """Process YouTube video - Demo Mode"""
    try:
        url = request.get("url") if request else "https://www.youtube.com/watch?v=demo"
        
        if "youtube.com" not in url and "youtu.be" not in url:
            return {
                "error": "Invalid YouTube URL",
                "message": "Please provide a valid YouTube URL"
            }
        
        logger.info(f"Processing video: {url}")
        
        return {
            "session_id": "session-demo-001",
            "video_url": url,
            "status": "processing",
            "chunk_count": 12,
            "message": "Video processing started successfully",
            "flashcards_generated": 15,
            "quiz_questions": 8
        }
    except Exception as e:
        logger.error(f"Video processing error: {str(e)}")
        return {
            "error": "Processing failed",
            "message": str(e)
        }


if __name__ == "__main__":
    import uvicorn
    
    uvicorn.run(
        app,
        host="0.0.0.0",
        port=8000,
        reload=True
    )
