from fastapi import APIRouter, HTTPException, status
from pydantic import BaseModel, HttpUrl
from datetime import datetime
from loguru import logger

from services import youtube_service, chunking_service, embedding_service
from core.exceptions import ValidationError, TranscriptUnavailable, DatabaseError
from db import postgres
from models.session_model import SessionResponse

router = APIRouter()


class VideoRequest(BaseModel):
    """Request to process YouTube video"""
    url: str
    title: str | None = None


@router.post("/process-video", response_model=SessionResponse, status_code=201)
async def process_video(request: VideoRequest):
    """
    Process YouTube video:
    1. Validate YouTube URL
    2. Extract video ID and metadata
    3. Fetch transcript from YouTube
    4. Split transcript into chunks
    5. Generate embeddings
    6. Store in pgvector
    7. Create session record
    
    Returns: SessionResponse with session_id and chunk_count
    """
    try:
        logger.info(f"Processing YouTube video: {request.url}")
        
        # Validate and extract video ID
        video_url = str(request.url)
        await youtube_service.validate_url(video_url)
        video_id = await youtube_service.extract_video_id(video_url)
        
        if not video_id:
            raise ValidationError("Invalid YouTube URL or video ID not found")
        
        logger.info(f"Extracted video ID: {video_id}")
        
        # Get video metadata
        try:
            video_meta = await youtube_service.get_video_meta(video_url)
        except Exception as e:
            logger.warning(f"Could not fetch video metadata: {str(e)}")
            video_meta = {
                "title": request.title or "Unknown Video",
                "video_id": video_id,
                "source": "youtube"
            }
        
        # Create session record first
        session = await postgres.create_session(
            source_type="youtube",
            original_data={
                "url": video_url,
                "video_id": video_id,
                "title": video_meta.get("title", "Unknown"),
                "metadata": video_meta
            }
        )
        session_id = session["id"]
        logger.info(f"Created session {session_id} for video {video_id}")
        
        # Fetch transcript
        try:
            transcript = await youtube_service.get_transcript(video_id)
            if not transcript or len(transcript.strip()) == 0:
                raise TranscriptUnavailable(f"No transcript available for video {video_id}")
        except Exception as e:
            logger.error(f"Failed to fetch transcript: {str(e)}")
            # Mark session as failed if transcript retrieval fails
            await postgres.update_session_status(session_id, "failed")
            raise TranscriptUnavailable(f"Could not retrieve transcript: {str(e)}")
        
        logger.info(f"Retrieved transcript ({len(transcript)} characters)")
        
        # Clean transcript text
        transcript = await youtube_service.clean_transcript(transcript)
        
        if not transcript or len(transcript.strip()) == 0:
            raise ValidationError("Transcript is empty after cleaning")
        
        # Split into chunks
        chunks = await chunking_service.split_text(transcript)
        if not chunks:
            raise ValidationError("Failed to chunk transcript")
        
        chunks = await chunking_service.add_metadata(
            chunks,
            {
                "source": "youtube",
                "video_id": video_id,
                "title": video_meta.get("title"),
                "url": video_url,
                "processed_at": datetime.utcnow().isoformat()
            }
        )
        
        # Embed texts and store vectors
        await embedding_service.store_vectors(session_id, chunks)
        logger.info(f"Stored {len(chunks)} embeddings for session {session_id}")
        
        # Update session status and chunk count
        await postgres.update_session_status(session_id, "completed")
        await postgres.update_session_chunk_count(session_id, len(chunks))
        
        # Fetch updated session
        updated_session = await postgres.get_session(session_id)
        
        logger.info(f"Video processing completed: {session_id} ({len(chunks)} chunks)")
        
        return SessionResponse(
            id=updated_session["id"],
            source_type=updated_session["source_type"],
            status=updated_session["status"],
            chunk_count=updated_session["chunk_count"],
            created_at=updated_session["created_at"],
            updated_at=updated_session["updated_at"]
        )
        
    except ValidationError as e:
        logger.error(f"Validation error: {str(e)}")
        raise HTTPException(status_code=422, detail=str(e))
    except TranscriptUnavailable as e:
        logger.error(f"Transcript unavailable: {str(e)}")
        raise HTTPException(status_code=400, detail=str(e))
    except DatabaseError as e:
        logger.error(f"Database error: {str(e)}")
        raise HTTPException(status_code=500, detail="Database operation failed")
    except Exception as e:
        logger.error(f"Unexpected error processing video: {str(e)}")
        raise HTTPException(status_code=500, detail="Internal server error")

