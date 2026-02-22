from typing import List, Dict, Any
from uuid import UUID
from openai import AsyncOpenAI
from loguru import logger

from core.config import settings
from db import vector_store

client = AsyncOpenAI(api_key=settings.openai_api_key, base_url=settings.openai_base_url)


async def embed_chunks(chunks: List[str], batch_size: int = 100) -> List[List[float]]:
    """
    Embed multiple chunks using OpenAI API
    Processes in batches to handle large numbers of chunks
    """
    try:
        embeddings = []
        
        # Process in batches
        for i in range(0, len(chunks), batch_size):
            batch = chunks[i : i + batch_size]
            
            logger.debug(f"Embedding batch {i // batch_size + 1} ({len(batch)} chunks)")
            
            response = await client.embeddings.create(
                model=settings.embedding_model,
                input=batch,
                encoding_format="float"
            )
            
            batch_embeddings = [item.embedding for item in response.data]
            embeddings.extend(batch_embeddings)
        
        logger.info(f"Embedded {len(chunks)} chunks")
        return embeddings
        
    except Exception as e:
        logger.error(f"Failed to embed chunks: {str(e)}")
        raise ValueError(f"Failed to embed chunks: {str(e)}")


async def embed_query(query: str) -> List[float]:
    """Embed a single query string"""
    try:
        logger.debug(f"Embedding query: {query[:50]}...")
        
        response = await client.embeddings.create(
            model=settings.embedding_model,
            input=query,
            encoding_format="float"
        )
        
        return response.data[0].embedding
        
    except Exception as e:
        logger.error(f"Failed to embed query: {str(e)}")
        raise ValueError(f"Failed to embed query: {str(e)}")


async def store_vectors(session_id: UUID, chunks: List[Dict[str, Any]]) -> None:
    """
    Embed chunks and store in pgvector
    """
    try:
        if not chunks:
            logger.warning("No chunks to embed and store")
            return
        
        texts = [chunk["content"] for chunk in chunks]
        
        logger.info(f"Embedding {len(texts)} chunks for session {session_id}")
        embeddings = await embed_chunks(texts)
        
        logger.info(f"Storing {len(embeddings)} vectors in database")
        await vector_store.store(session_id, chunks, embeddings)
        
        logger.info(f"Successfully embedded and stored {len(embeddings)} vectors")
        
    except Exception as e:
        logger.error(f"Failed to store vectors: {str(e)}")
        raise ValueError(f"Failed to store vectors: {str(e)}")
