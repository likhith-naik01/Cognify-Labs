from typing import List, Dict, Any
from uuid import UUID
from loguru import logger

from core.database import get_db_connection
from core.exceptions import DatabaseError


async def store(session_id: UUID, chunks: List[Dict[str, Any]], embeddings: List[List[float]]) -> None:
    """Store document chunks with embeddings in pgvector"""
    try:
        async with get_db_connection() as conn:
            for chunk, embedding in zip(chunks, embeddings):
                await conn.execute("""
                    INSERT INTO document_chunks (id, session_id, content, embedding, chunk_index, metadata)
                    VALUES (gen_random_uuid(), $1, $2, $3, $4, $5)
                """,
                session_id,
                chunk["content"],
                embedding,
                chunk.get("index", 0),
                chunk.get("metadata", {})
                )
        logger.info(f"Stored {len(chunks)} document chunks with embeddings for session {session_id}")
    except Exception as e:
        logger.error(f"Failed to store vectors: {str(e)}")
        raise DatabaseError(f"Failed to store vectors: {str(e)}")


async def similarity_search(session_id: UUID, query_embedding: List[float], top_k: int = 5) -> List[Dict[str, Any]]:
    """Search similar chunks using pgvector cosine distance"""
    try:
        async with get_db_connection() as conn:
            rows = await conn.fetch("""
                SELECT 
                    id::text,
                    session_id::text,
                    content,
                    chunk_index,
                    metadata,
                    (1 - (embedding <=> $2::vector)) as similarity,
                    created_at
                FROM document_chunks
                WHERE session_id = $1
                ORDER BY embedding <=> $2::vector
                LIMIT $3
            """, session_id, query_embedding, top_k)
        
        results = []
        for row in rows:
            results.append({
                "id": row["id"],
                "session_id": row["session_id"],
                "content": row["content"],
                "chunk_index": row["chunk_index"],
                "metadata": row["metadata"],
                "similarity": float(row["similarity"]) if row["similarity"] else 0.0,
                "created_at": row["created_at"]
            })
        
        logger.debug(f"Found {len(results)} similar chunks for session {session_id}")
        return results
    except Exception as e:
        logger.error(f"Failed to search vectors: {str(e)}")
        raise DatabaseError(f"Failed to search vectors: {str(e)}")


async def get_session_chunks(session_id: UUID, limit: int = 100) -> List[Dict[str, Any]]:
    """Get all chunks for a session"""
    try:
        async with get_db_connection() as conn:
            rows = await conn.fetch("""
                SELECT 
                    id::text,
                    session_id::text,
                    content,
                    chunk_index,
                    metadata,
                    created_at
                FROM document_chunks
                WHERE session_id = $1
                ORDER BY chunk_index ASC
                LIMIT $2
            """, session_id, limit)
        
        return [dict(row) for row in rows]
    except Exception as e:
        logger.error(f"Failed to get session chunks: {str(e)}")
        raise DatabaseError(f"Failed to get session chunks: {str(e)}")
