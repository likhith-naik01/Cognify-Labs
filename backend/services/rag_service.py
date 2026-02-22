from typing import List, Dict, Any
from uuid import UUID
from loguru import logger

from db import vector_store
from services.embedding_service import embed_query
from core.config import settings
from core.exceptions import SessionNotFound


async def retrieve(session_id: UUID, query: str = "") -> List[Dict[str, Any]]:
    """
    Retrieve similar chunks from vector store using RAG
    If no query provided, retrieves generic context
    """
    try:
        if not query:
            query = "main points summary"
        
        logger.debug(f"Retrieving context for query: {query[:50]}...")
        
        query_embedding = await embed_query(query)
        chunks = await vector_store.similarity_search(
            session_id,
            query_embedding,
            top_k=settings.top_k_chunks
        )
        
        if not chunks:
            logger.warning(f"No similar chunks found for session {session_id}")
            return []
        
        logger.info(f"Retrieved {len(chunks)} similar chunks")
        return chunks
        
    except Exception as e:
        logger.error(f"Failed to retrieve context: {str(e)}")
        raise ValueError(f"Failed to retrieve context: {str(e)}")


async def build_context(chunks: List[Dict[str, Any]]) -> str:
    """
    Build a context string from retrieved chunks
    Orders by similarity and concatenates content
    """
    try:
        if not chunks:
            return ""
        
        # Sort by similarity (descending) if available
        sorted_chunks = sorted(
            chunks,
            key=lambda x: x.get("similarity", 0),
            reverse=True
        )
        
        context_parts = []
        for chunk in sorted_chunks:
            content = chunk.get("content", "")
            if content:
                context_parts.append(content)
        
        context = "\n\n".join(context_parts)
        
        logger.debug(f"Built context from {len(chunks)} chunks ({len(context)} characters)")
        return context
        
    except Exception as e:
        logger.error(f"Failed to build context: {str(e)}")
        raise ValueError(f"Failed to build context: {str(e)}")


async def similarity_search(session_id: UUID, embedding: List[float]) -> List[Dict[str, Any]]:
    """Direct similarity search"""
    try:
        return await vector_store.similarity_search(session_id, embedding)
    except Exception as e:
        logger.error(f"Failed to perform similarity search: {str(e)}")
        raise ValueError(f"Failed to perform similarity search: {str(e)}")


async def rerank(chunks: List[Dict[str, Any]], query: str = "") -> List[Dict[str, Any]]:
    """
    Rerank chunks by relevance to query
    Simple implementation sorts by similarity score
    """
    try:
        if not query:
            # Already sorted by similarity from vector search
            return chunks
        
        # Sort by similarity score (descending)
        sorted_chunks = sorted(
            chunks,
            key=lambda x: x.get("similarity", 0),
            reverse=True
        )
        
        logger.debug(f"Reranked {len(chunks)} chunks")
        return sorted_chunks
        
    except Exception as e:
        logger.error(f"Failed to rerank chunks: {str(e)}")
        return chunks
