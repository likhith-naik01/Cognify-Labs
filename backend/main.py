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
    logger.info("🚀 Starting LearnMind AI Backend...")
    logger.info(f"Environment: {settings.environment}")
    logger.info(f"Debug: {settings.debug}")
    logger.info(f"API Prefix: {settings.api_v1_prefix}")
    
    try:
        await init_db()
        logger.info("✅ Database initialized successfully")
    except Exception as e:
        logger.error(f"❌ Failed to initialize database: {str(e)}")
        raise
    
    logger.info("🎉 Application startup complete!")
    
    yield
    
    # ─────────────────────────────────────────────
    # SHUTDOWN
    # ─────────────────────────────────────────────
    logger.info("🛑 Shutting down LearnMind AI Backend...")
    
    try:
        await close_db()
        logger.info("✅ Database connection closed")
    except Exception as e:
        logger.error(f"❌ Error closing database: {str(e)}")
    
    logger.info("👋 Application shutdown complete!")


# Create FastAPI app
app = FastAPI(
    title="LearnMind AI",
    version="1.0.0",
    description="AI-powered learning platform converting YouTube videos and PDFs into flashcards, quizzes, and AI-powered chat",
    docs_url=f"{settings.api_v1_prefix}/docs",
    openapi_url=f"{settings.api_v1_prefix}/openapi.json",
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
    prefix=f"{settings.api_v1_prefix}/videos",
    tags=["Videos"]
)

# PDF processing routes
app.include_router(
    routes_pdf.router,
    prefix=f"{settings.api_v1_prefix}/pdfs",
    tags=["PDFs"]
)

# Flashcard routes
app.include_router(
    routes_flashcards.router,
    prefix=f"{settings.api_v1_prefix}/flashcards",
    tags=["Flashcards"]
)

# Quiz routes
app.include_router(
    routes_quiz.router,
    prefix=f"{settings.api_v1_prefix}/quiz",
    tags=["Quiz"]
)

# Chat routes
app.include_router(
    routes_chat.router,
    prefix=f"{settings.api_v1_prefix}/chat",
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
        "service": "LearnMind AI Backend",
        "version": "1.0.0"
    }


@app.get(f"{settings.api_v1_prefix}/health", tags=["Health"])
async def api_health_check():
    """
    API health check endpoint.
    Returns service status and configuration info.
    """
    return {
        "status": "ok",
        "service": "LearnMind AI API",
        "version": "1.0.0",
        "environment": settings.environment,
        "debug": settings.debug
    }


@app.get("/", tags=["Info"])
async def root():
    """
    Root endpoint with API information.
    """
    return {
        "name": "LearnMind AI Backend",
        "version": "1.0.0",
        "description": "AI-powered learning platform",
        "docs": f"{settings.api_v1_prefix}/docs",
        "health": "/health"
    }


if __name__ == "__main__":
    import uvicorn
    
    uvicorn.run(
        app,
        host="0.0.0.0",
        port=8000,
        reload=settings.debug,
        log_level=settings.log_level.lower()
    )
