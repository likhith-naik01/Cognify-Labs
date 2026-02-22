# LearnMind AI - Backend API

Powerful FastAPI backend for AI-driven learning platform. Convert YouTube videos and PDFs into flashcards, quizzes, and interactive AI chat.

## 🚀 Features

- **YouTube Processing**: Fetch transcripts, validate URLs, extract video metadata
- **PDF Processing**: Extract text, count pages, validate documents
- **Smart Chunking**: RecursiveCharacterTextSplitter with deduplication
- **Vector Search**: pgvector integration with HNSW index for semantic search
- **AI Generation**: GPT-4.1 JSON Mode for flashcards and quizzes
- **RAG Pipeline**: Retrieval-Augmented Generation for context-aware responses
- **SSE Streaming**: Real-time word-by-word chat responses
- **Security**: CORS, rate limiting, async/await throughout
- **Logging**: Comprehensive loguru setup

## 📋 Tech Stack

- **Framework**: FastAPI 0.104.1
- **Database**: PostgreSQL + pgvector
- **Async**: asyncpg, asyncio
- **AI**: OpenAI GPT-4.1, text-embedding-3-small
- **Text Processing**: LangChain, PyMuPDF
- **Media**: youtube-transcript-api

## 🛠️ Setup

### 1. Prerequisites

- Python 3.11+
- PostgreSQL 13+ with pgvector extension
- OpenAI API key

### 2. Environment Setup

```bash
# Copy environment template
cp .env.example .env

# Edit .env with your values
OPENAI_API_KEY=sk-...
DATABASE_URL=postgresql+asyncpg://user:password@localhost:5432/learnmind_db
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Database Setup

```bash
# The migrations will run automatically on startup
# Or manually:
psql -U postgres -d learnmind_db -f db/migrations/001_init.sql
psql -U postgres -d learnmind_db -f db/migrations/002_vector.sql
```

### 5. Run Application

```bash
# Development with auto-reload
uvicorn main:app --reload

# Production
gunicorn -w 4 -k uvicorn.workers.UvicornWorker main:app
```

## 🐳 Docker Setup

```bash
# Using docker-compose
docker-compose up -d

# Access:
# - Backend: http://localhost:8000
# - API Docs: http://localhost:8000/api/v1/docs
# - pgAdmin: http://localhost:5050
```

## 📚 API Endpoints

### Videos (`/api/v1/videos`)
- `POST /process-video` - Process YouTube video

### PDFs (`/api/v1/pdfs`)
- `POST /process-pdf` - Upload and process PDF
- `GET /{session_id}` - Get session status (TODO)

### Flashcards (`/api/v1/flashcards`)
- `GET /{session_id}` - List flashcards
- `POST /generate` - Generate flashcards from session
- `DELETE /{session_id}` - Delete flashcards

### Quiz (`/api/v1/quiz`)
- `GET /{session_id}` - Get quiz questions
- `POST /generate` - Generate quiz from session
- `POST /submit` - Submit answers and get score

### Chat (`/api/v1/chat`)
- `GET /history/{session_id}` - Get chat history
- `POST /message` - Send message, get SSE stream
- `POST /clear/{session_id}` - Clear chat history

### Health
- `GET /health` - Basic health check
- `GET /api/v1/health` - API health check

## 🔐 Security Features

### CORS Configuration
Configured origins in `core/security.py`:
```python
CORS_ORIGINS = ["http://localhost:3000", "https://yourdomain.com"]
```

### Rate Limiting
Default: 1000 requests/minute per IP
Configured in `core/security.py`

### Authentication
- No authentication for MVP
- Environment variables protect sensitive keys
- Request validation via Pydantic models

## 📊 Database Schema

### Sessions Table
```sql
- id (UUID primary key)
- source_type (youtube | pdf)
- status (processing | completed | failed)
- chunk_count (integer)
- original_data (JSONB)
- created_at, updated_at (timestamps)
```

### Document Chunks Table (pgvector)
```sql
- id (UUID primary key)
- session_id (foreign key)
- content (text)
- embedding (vector 1536)
- metadata (JSONB)
- created_at (timestamp)
```

### Flashcards Table
```sql
- id (UUID)
- session_id (foreign key)
- question (text)
- answer (text)
- topic (text)
- created_at (timestamp)
```

### Quiz Questions Table
```sql
- id (UUID)
- session_id (foreign key)
- question (text)
- options (JSONB array)
- correct_index (integer 0-3)
- created_at (timestamp)
```

### Chat History Table
```sql
- id (UUID)
- session_id (foreign key)
- role (user | assistant)
- content (text)
- created_at (timestamp)
```

## 🎯 Service Architecture

### youtube_service.py
Handles YouTube URL validation, video ID extraction, transcript fetching with auto-generated captions fallback.

### pdf_service.py
PDF extraction using PyMuPDF, page counting, text cleaning and validation.

### chunking_service.py
Text splitting with RecursiveCharacterTextSplitter, metadata addition, deduplication.

### embedding_service.py
OpenAI API integration for embeddings with batch processing support.

### rag_service.py
Retrieval-Augmented Generation: context retrieval via cosine similarity, reranking.

### flashcard_service.py
GPT-4.1 JSON Mode generation, question-answer-topic format.

### quiz_service.py
MCQ generation with 4 options, option shuffling for display, server-side answer validation.

### chat_service.py
SSE streaming implementation, word-by-word output, RAG context integration.

## 🔄 Data Flow

### Video Processing
1. User submits YouTube URL
2. System validates and extracts video ID
3. Fetches transcript from YouTube API
4. Splits text into chunks (800 chars, 150 overlap)
5. Generates embeddings (1536-dim) for each chunk
6. Stores in pgvector with HNSW index
7. Creates session record

### Flashcard Generation
1. User requests flashcard generation
2. System retrieves top-K chunks via cosine similarity
3. Builds context from retrieved chunks
4. Calls GPT-4.1 with system prompt
5. Returns JSON with questions/answers/topics
6. Saves to database
7. Frontend displays to user

### Quiz Generation
1. Similar to flashcards
2. GPT generates MCQ questions
3. Stores correct answers server-side
4. Returns questions WITHOUT answer indices
5. User submits answers
6. Server validates against stored answers
7. Returns score and correct answers

### Chat Streaming
1. User sends message
2. System retrieves relevant context chunks
3. Builds full prompt with context
4. Opens SSE connection
5. Streams response word-by-word
6. Frontend displays in real-time
7. Saves complete message when done

## 📝 Logging

Uses `loguru` with dual output:
- Console: Colored, human-readable
- File: `logs/app.log` with rotation

```python
from loguru import logger
logger.info("Message")
logger.error("Error", exc_info=True)
```

## 🧪 Testing

```bash
# Install dev dependencies
pip install -r requirements-dev.txt

# Run tests
pytest

# With coverage
pytest --cov=services --cov=api
```

## 🚀 Deployment

### Vercel (Frontend)
- Configure `NEXT_PUBLIC_API_URL` to backend domain

### Railway/Render (Backend)
1. Push to GitHub
2. Connect repository
3. Set environment variables
4. Deploy

### Docker
```bash
docker build -t learnmind-backend .
docker run -p 8000:8000 --env-file .env learnmind-backend
```

## 📖 Documentation

- API Docs: `http://localhost:8000/api/v1/docs`
- ReDoc: `http://localhost:8000/api/v1/redoc`

## 🐛 Troubleshooting

### Database Connection Failed
```
Check DATABASE_URL in .env
Ensure PostgreSQL is running
Verify pgvector extension: CREATE EXTENSION IF NOT EXISTS vector;
```

### Transcript Not Available
```
Some videos have disabled transcripts
System tries auto-generated captions as fallback
Check youtube-transcript-api supports the video
```

### Rate Limit Exceeded
```
Default: 1000/minute per IP
Modify in core/security.py
Use X-RateLimit-* headers to check limits
```

## 📞 Support

For issues or questions:
1. Check logs: `logs/app.log`
2. Test endpoint in Swagger UI: `/api/v1/docs`
3. Verify environment variables
4. Check database connection

## 📄 License

MIT License
