from typing import Dict, Any
import fitz  # PyMuPDF
from loguru import logger


async def extract_text(pdf_content: bytes) -> str:
    """
    Extract text from PDF content (bytes)
    Returns concatenated text from all pages
    """
    try:
        doc = fitz.open(stream=pdf_content, filetype="pdf")
        text = ""
        
        for page_num, page in enumerate(doc):
            page_text = page.get_text()
            text += page_text + "\n"
        
        doc.close()
        
        if not text or len(text.strip()) == 0:
            raise ValueError("PDF contains no extractable text")
        
        logger.info(f"Extracted {len(text)} characters from PDF")
        return text
        
    except Exception as e:
        logger.error(f"Failed to extract PDF text: {str(e)}")
        raise ValueError(f"Failed to extract PDF text: {str(e)}")


async def validate_pdf(pdf_content: bytes) -> bool:
    """Validate that content is a valid PDF"""
    try:
        doc = fitz.open(stream=pdf_content, filetype="pdf")
        is_valid = True
        doc.close()
        return is_valid
    except Exception as e:
        logger.error(f"PDF validation failed: {str(e)}")
        return False


async def get_page_count(pdf_content: bytes) -> int:
    """Get the number of pages in a PDF"""
    try:
        doc = fitz.open(stream=pdf_content, filetype="pdf")
        count = doc.page_count
        doc.close()
        return count
    except Exception as e:
        logger.error(f"Failed to get page count: {str(e)}")
        raise ValueError(f"Failed to get page count: {str(e)}")


async def clean_text(text: str) -> str:
    """Clean PDF extracted text"""
    import re
    # Remove multiple consecutive newlines
    text = re.sub(r'\n\n+', '\n', text)
    # Remove leading/trailing whitespace
    text = text.strip()
    return text
