"""
LearnMind AI - Services Package

Core business logic services that handle:
- Document processing (YouTube, PDF)
- Text processing (chunking, deduplication)
- Vector operations (embeddings, similarity search)
- Content generation (flashcards, quizzes, chat)
- Retrieval-Augmented Generation (RAG) pipeline

All services are async-first and integrated with FastAPI routes.
"""

from . import (
    youtube_service,
    pdf_service,
    chunking_service,
    embedding_service,
    rag_service,
    flashcard_service,
    quiz_service,
    chat_service,
)

__all__ = [
    "youtube_service",
    "pdf_service", 
    "chunking_service",
    "embedding_service",
    "rag_service",
    "flashcard_service",
    "quiz_service",
    "chat_service",
]