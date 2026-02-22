from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from slowapi import Limiter
from slowapi.util import get_remote_address
from slowapi.errors import RateLimitExceeded
from fastapi.responses import JSONResponse
from loguru import logger

from core.config import settings

limiter = Limiter(key_func=get_remote_address, default_limits=["1000/minute"])


def setup_security(app: FastAPI):
    """Setup CORS, rate limiting, and security middleware"""
    
    # CORS Middleware
    app.add_middleware(
        CORSMiddleware,
        allow_origins=settings.cors_origins,
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
        expose_headers=["Content-Type"],
        max_age=3600,
    )
    
    # Rate Limiter exception handler
    @app.exception_handler(RateLimitExceeded)
    async def rate_limit_handler(request: Request, exc: RateLimitExceeded):
        return JSONResponse(
            status_code=429,
            content={
                "error": "Rate limit exceeded",
                "code": 429,
                "detail": "Too many requests. Please try again later."
            }
        )
    
    # Add limiter to app state
    app.state.limiter = limiter
    
    logger.info(f"Security configured with CORS origins: {settings.cors_origins}")
