from pydantic_settings import BaseSettings
from functools import lru_cache
from typing import List


class Settings(BaseSettings):
    # OpenAI Configuration
    openai_api_key: str
    openai_model: str = "gpt-4-1"
    embedding_model: str = "text-embedding-3-small"
    openai_base_url: str = "https://api.openai.com/v1"
    
    # Database Configuration
    database_url: str
    
    # Text Processing
    chunk_size: int = 800
    chunk_overlap: int = 150
    top_k_chunks: int = 5
    
    # Content Limits
    max_flashcards: int = 15
    max_quiz_questions: int = 10
    max_file_size_mb: int = 20
    
    # CORS Configuration
    cors_origins: List[str] = ["http://localhost:3000", "http://localhost:8000"]
    
    # API Configuration
    api_prefix: str = "/api/v1"
    environment: str = "development"
    
    @property
    def max_file_size(self) -> int:
        return self.max_file_size_mb * 1024 * 1024
    
    class Config:
        env_file = ".env"
        case_sensitive = False


@lru_cache()
def get_settings() -> Settings:
    return Settings()


settings = get_settings()
