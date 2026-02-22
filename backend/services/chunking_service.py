from typing import List, Dict, Any
from langchain.text_splitter import RecursiveCharacterTextSplitter
from loguru import logger

from core.config import settings


async def split_text(text: str) -> List[Dict[str, Any]]:
    """
    Split text into chunks using RecursiveCharacterTextSplitter
    Returns list of chunks with index and content
    """
    try:
        splitter = RecursiveCharacterTextSplitter(
            chunk_size=settings.chunk_size,
            chunk_overlap=settings.chunk_overlap,
            separators=["\n\n", "\n", ". ", " ", ""],
            length_function=len,
        )
        
        chunks_text = splitter.split_text(text)
        
        chunks = [
            {
                "content": chunk,
                "index": i,
                "metadata": {}
            }
            for i, chunk in enumerate(chunks_text)
        ]
        
        logger.info(f"Split text into {len(chunks)} chunks")
        return chunks
        
    except Exception as e:
        logger.error(f"Failed to split text: {str(e)}")
        raise ValueError(f"Failed to split text: {str(e)}")


async def add_metadata(chunks: List[Dict[str, Any]], metadata: Dict[str, Any]) -> List[Dict[str, Any]]:
    """Add metadata to chunks"""
    try:
        for chunk in chunks:
            chunk["metadata"].update(metadata)
        
        logger.info(f"Added metadata to {len(chunks)} chunks")
        return chunks
        
    except Exception as e:
        logger.error(f"Failed to add metadata: {str(e)}")
        raise ValueError(f"Failed to add metadata: {str(e)}")


async def deduplicate(chunks: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """Remove duplicate chunks based on content"""
    try:
        seen = set()
        unique = []
        
        for i, chunk in enumerate(chunks):
            content_hash = hash(chunk["content"])
            if content_hash not in seen:
                seen.add(content_hash)
                chunk["index"] = i  # Reindex
                unique.append(chunk)
        
        removed_count = len(chunks) - len(unique)
        if removed_count > 0:
            logger.info(f"Removed {removed_count} duplicate chunks")
        
        return unique
        
    except Exception as e:
        logger.error(f"Failed to deduplicate chunks: {str(e)}")
        raise ValueError(f"Failed to deduplicate chunks: {str(e)}")
