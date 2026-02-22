from typing import Dict, Any
from youtube_transcript_api import YouTubeTranscriptApi
from youtube_transcript_api._errors import TranscriptsDisabled, NoTranscriptFound
from loguru import logger
import re


async def validate_url(url: str) -> bool:
    """Validate YouTube URL format"""
    youtube_regex = r"(https?://)?(www\.youtube\.com|youtu\.be)"
    return bool(re.match(youtube_regex, url))


async def extract_video_id(url: str) -> str:
    """Extract video ID from YouTube URL"""
    # Handle youtube.com format
    if "youtube.com" in url:
        match = re.search(r"v=([a-zA-Z0-9_-]{11})", url)
        if match:
            return match.group(1)
    
    # Handle youtu.be format
    if "youtu.be" in url:
        match = re.search(r"youtu\.be/([a-zA-Z0-9_-]{11})", url)
        if match:
            return match.group(1)
    
    raise ValueError("Could not extract video ID from URL")


async def get_transcript(url: str) -> str:
    """
    Fetch YouTube video transcript
    Returns the full transcript as a single string
    """
    try:
        video_id = await extract_video_id(url)
        
        logger.info(f"Fetching transcript for video: {video_id}")
        
        try:
            transcript_list = YouTubeTranscriptApi.get_transcript(video_id)
        except (TranscriptsDisabled, NoTranscriptFound):
            # Try to get auto-generated captions
            try:
                transcript_list = YouTubeTranscriptApi.get_transcript(video_id, languages=['en'])
            except Exception:
                raise ValueError("No transcript available for this video")
        
        # Combine all transcript segments
        transcript = " ".join([item["text"] for item in transcript_list])
        
        if not transcript or len(transcript.strip()) == 0:
            raise ValueError("Transcript is empty")
        
        logger.info(f"Successfully fetched transcript ({len(transcript)} characters)")
        return transcript
        
    except Exception as e:
        logger.error(f"Failed to fetch transcript: {str(e)}")
        raise ValueError(f"Failed to fetch transcript: {str(e)}")


async def get_video_meta(url: str) -> Dict[str, Any]:
    """Get video metadata from URL"""
    try:
        video_id = await extract_video_id(url)
        
        return {
            "video_id": video_id,
            "source": "youtube",
            "url": url,
            "title": f"YouTube Video - {video_id}"
        }
    except Exception as e:
        logger.error(f"Failed to get video metadata: {str(e)}")
        raise ValueError(f"Failed to get video metadata: {str(e)}")


async def clean_transcript(text: str) -> str:
    """Clean transcript by removing extra whitespace"""
    # Remove multiple spaces
    text = re.sub(r'\s+', ' ', text)
    # Remove leading/trailing whitespace
    text = text.strip()
    return text
