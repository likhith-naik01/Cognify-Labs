from fastapi import APIRouter, UploadFile, File, HTTPException, status
from uuid import UUID
from datetime import datetime
from loguru import logger

from services import pdf_service, chunking_service, embedding_service
from core.config import settings
from core.exceptions import FileTooLarge, ValidationError, DatabaseError
from db import postgres
from models.session_model import SessionResponse

router = APIRouter()


@router.post("/process-pdf", response_model=SessionResponse, status_code=201)
async def process_pdf(file: UploadFile = File(...)):
    """
    Process PDF file:
    1. Validate file size/type
    2. Extract text content
    3. Split into chunks
    4. Generate embeddings
    5. Store in pgvector
    6. Create session record
    
    Returns: SessionResponse with session_id and chunk_count
    """
    try:
        logger.info(f"Processing PDF: {file.filename}")
        
        # Validate file
        if not file.filename.endswith(".pdf"):
            raise ValidationError("Only PDF files are supported")
        
        if file.size and file.size > settings.max_file_size:
            logger.warning(f"File too large: {file.size} bytes")
            raise FileTooLarge(f"File exceeds {settings.max_file_size_mb}MB limit")
        
        # Create session record first
        session = await postgres.create_session(
            source_type="pdf",
            original_data={"filename": file.filename}
        )
        session_id = session["id"]
        logger.info(f"Created session {session_id} for PDF processing")
        
        # Extract text from PDF
        content = await file.read()
        if not content:
            raise ValidationError("PDF file is empty")
        
        text = await pdf_service.extract_text(content)
        page_count = await pdf_service.get_page_count(content)
        
        if not text or len(text.strip()) == 0:
            raise ValidationError("PDF contains no extractable text")
        
        logger.info(f"Extracted {len(text)} characters from {page_count} pages")
        
        # Split into chunks
        chunks = await chunking_service.split_text(text)
        if not chunks:
            raise ValidationError("Failed to split text into chunks")
        
        chunks = await chunking_service.add_metadata(
            chunks,
            {
                "source": "pdf",
                "filename": file.filename,
                "pages": page_count,
                "uploaded_at": datetime.utcnow().isoformat()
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
        
        logger.info(f"PDF processing completed: {session_id}")
        
        return SessionResponse(
            id=updated_session["id"],
            source_type=updated_session["source_type"],
            status=updated_session["status"],
            chunk_count=updated_session["chunk_count"],
            created_at=updated_session["created_at"],
            updated_at=updated_session["updated_at"]
        )
        
    except FileTooLarge as e:
        logger.error(f"File too large: {str(e)}")
        raise HTTPException(status_code=413, detail=str(e))
    except ValidationError as e:
        logger.error(f"Validation error: {str(e)}")
        raise HTTPException(status_code=422, detail=str(e))
    except DatabaseError as e:
        logger.error(f"Database error: {str(e)}")
        raise HTTPException(status_code=500, detail="Database operation failed")
    except Exception as e:
        logger.error(f"Unexpected error processing PDF: {str(e)}")
        raise HTTPException(status_code=500, detail="Internal server error")
