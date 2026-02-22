# LearnMind AI - Project Structure

Complete documentation of the project architecture and file organization.

## 📁 Directory Tree

```
learnmind-ai/
├── backend/                          # FastAPI Python Backend
│   ├── main.py                       # Application entry point
│   ├── requirements.txt              # Python dependencies
│   ├── Dockerfile                    # Container configuration
│   ├── .env.example                  # Environment template
│   ├── README.md                     # Backend documentation
│   │
│   ├── core/                         # Core infrastructure
│   │   ├── __init__.py
│   │   ├── config.py                 # Settings from environment variables
│   │   ├── database.py               # asyncpg connection pool
│   │   ├── security.py               # CORS, rate limiting, middleware
│   │   └── exceptions.py             # Custom exception classes
│   │
│   ├── models/                       # Pydantic data models
│   │   ├── __init__.py
│   │   ├── session_model.py          # Session records
│   │   ├── flashcard_model.py        # Flashcard cards
│   │   ├── quiz_model.py             # Quiz questions
│   │   └── chat_model.py             # Chat messages
│   │
│   ├── db/                           # Database utilities
│   │   ├── __init__.py
│   │   ├── postgres.py               # Async CRUD operations
│   │   ├── vector_store.py           # pgvector operations
│   │   └── migrations/               # SQL migration files
│   │       ├── 001_init.sql          # Schema: sessions, flashcards, quiz, chat
│   │       └── 002_vector.sql        # pgvector extension, document_chunks table
│   │
│   ├── services/                     # Business logic services
│   │   ├── __init__.py
│   │   ├── youtube_service.py        # YouTube URL validation, transcript fetching
│   │   ├── pdf_service.py            # PDF text extraction, validation
│   │   ├── chunking_service.py       # Text splitting, deduplication
│   │   ├── embedding_service.py      # OpenAI embeddings batch processing
│   │   ├── rag_service.py            # Retrieval-Augmented Generation
│   │   ├── flashcard_service.py      # GPT-4.1 flashcard generation
│   │   ├── quiz_service.py           # GPT-4.1 quiz generation, answer validation
│   │   └── chat_service.py           # SSE streaming chat responses
│   │
│   ├── api/                          # REST API routes
│   │   ├── __init__.py
│   │   ├── routes_video.py           # POST /videos/process-video
│   │   ├── routes_pdf.py             # POST /pdfs/process-pdf
│   │   ├── routes_flashcards.py      # GET/POST/DELETE flashcards
│   │   ├── routes_quiz.py            # GET/POST quiz endpoints
│   │   └── routes_chat.py            # GET/POST chat streaming
│   │
│   ├── prompts/                      # AI system prompts
│   │   ├── flashcard_prompt.txt      # Flashcard generation instructions
│   │   ├── quiz_prompt.txt           # Quiz generation instructions
│   │   └── chat_prompt.txt           # AI tutor instructions
│   │
│   ├── logs/                         # Application logs (generated at runtime)
│   │   └── app.log
│   │
│   └── tests/ (optional)             # Test files
│       ├── test_routes.py            # API endpoint tests
│       ├── test_services.py          # Service unit tests
│       └── conftest.py               # Pytest configuration
│
├── frontend/                         # Next.js 14 React Frontend  
│   ├── package.json
│   ├── next.config.js
│   ├── tailwind.config.ts
│   ├── tsconfig.json
│   ├── .env.local.example
│   ├── public/                       # Static assets
│   ├── src/
│   │   ├── app/                      # Next.js App Router pages/layouts
│   │   │   ├── layout.tsx            # Root layout
│   │   │   ├── page.tsx              # Home page
│   │   │   ├── dashboard/            # Dashboard pages
│   │   │   ├── upload/               # Upload pages
│   │   │   ├── flashcards/           # Flashcard pages
│   │   │   ├── quiz/                 # Quiz pages
│   │   │   ├── chat/                 # Chat pages
│   │   │   └── api/                  # API routes (if needed)
│   │   │
│   │   ├── components/               # Reusable React components
│   │   │   ├── common/               # Common UI components
│   │   │   ├── forms/                # Form components
│   │   │   ├── cards/                # Card components
│   │   │   ├── modals/               # Modal components
│   │   │   ├── layout/               # Layout components
│   │   │   └── loading/              # Loading states
│   │   │
│   │   ├── hooks/                    # Custom React hooks
│   │   │   ├── useApi.ts             # API call hook
│   │   │   ├── useAuth.ts            # Auth hook
│   │   │   ├── useForm.ts            # Form handling hook
│   │   │   └── useSession.ts         # Session management hook
│   │   │
│   │   ├── lib/                      # Utility functions
│   │   │   ├── api.ts                # API client configuration
│   │   │   ├── constants.ts          # App constants
│   │   │   └── utils.ts              # Helper functions
│   │   │
│   │   ├── store/                    # Zustand state management
│   │   │   ├── useStore.ts           # Main store
│   │   │   ├── sessionStore.ts       # Session state
│   │   │   └── uiStore.ts            # UI state
│   │   │
│   │   ├── styles/                   # Global styles
│   │   │   ├── globals.css           # Global CSS
│   │   │   └── theme.css             # Theme/colors
│   │   │
│   │   └── config/                   # Configuration files
│   │       └── config.ts             # App configuration
│   │
│   └── README.md                     # Frontend documentation
│
├── docker-compose.yml                # Multi-container orchestration
├── Makefile                          # Development commands
├── SETUP.md                          # Setup and installation guide
├── PROJECT_STRUCTURE.md              # This file
├── README.md                         # Main project README
├── .gitignore
└── .env.example                      # Environment template (root level)
```

---

## 📊 Backend Architecture

### Layer 1: API Routes (`/api`)
- **routes_video.py**: YouTube processing endpoint
- **routes_pdf.py**: PDF upload processing endpoint  
- **routes_flashcards.py**: Flashcard CRUD and generation
- **routes_quiz.py**: Quiz generation and submission
- **routes_chat.py**: Chat streaming endpoint

### Layer 2: Services (`/services`)
Core business logic - standalone, testable, reusable:
- Document processing (youtube, pdf)
- Text processing (chunking, embeddings)
- Content generation (flashcards, quiz, chat)
- RAG pipeline coordination

### Layer 3: Data Access (`/db`)
Database operations:
- **postgres.py**: Async CRUD for all tables
- **vector_store.py**: pgvector similarity search
- **migrations/**: SQL schema definitions

### Layer 4: Core (`/core`)
Infrastructure and configuration:
- **config.py**: Environment variables
- **database.py**: Connection pooling
- **security.py**: CORS, rate limiting
- **exceptions.py**: Custom error handling

### Layer 5: Models (`/models`)
Pydantic v2 schemas for validation and serialization

---

## 🔄 Data Flow Examples

### Processing a YouTube Video

```
Frontend: POST /api/v1/videos/process-video
    ↓
routes_video.py: Validates URL
    ↓
youtube_service: Extracts video_id, fetches transcript
    ↓
chunking_service: Splits text into chunks (800 chars, 150 overlap)
    ↓
embedding_service: Calls OpenAI API for 1536-dim embeddings
    ↓
vector_store.py: Stores chunks + embeddings in pgvector
    ↓
postgres.py: Creates session record, updates chunk_count
    ↓
Database: Stores in sessions, document_chunks tables
    ↓
Response: SessionResponse with session_id, chunk_count
```

### Generating Flashcards

```
Frontend: POST /api/v1/flashcards/generate
    ↓
routes_flashcards.py: Validates session exists
    ↓
rag_service: Retrieves top-5 chunks via cosine similarity
    ↓
rag_service.build_context: Concatenates chunks into context
    ↓
flashcard_service.generate: Calls GPT-4.1 with context
    ↓
flashcard_service.save: Stores results in database
    ↓
Response: Array of flashcards (question, answer, topic)
```

### Chat Streaming

```
Frontend: POST /api/v1/chat/message (with EventSource)
    ↓
routes_chat.py: Validates session and message
    ↓
rag_service: Retrieves relevant chunks
    ↓
chat_service.stream_response: Opens SSE connection
    ↓
OpenAI: Streams response tokens
    ↓
SSE: Yields word by word to frontend
    ↓
chat_service.save_message: Stores after streaming completes
    ↓
Frontend: Displays words as they arrive in real-time
```

---

## 🗄️ Database Schema

### sessions Table
```sql
- id (UUID, primary key)
- source_type (TEXT: youtube | pdf)
- status (TEXT: processing | completed | failed)
- chunk_count (INTEGER)
- original_data (JSONB: metadata)
- created_at (TIMESTAMP)
- updated_at (TIMESTAMP)
- Indexes: session_id, created_at
```

### document_chunks Table (pgvector)
```sql
- id (UUID, primary key)
- session_id (UUID, foreign key -> sessions)
- content (TEXT)
- embedding (VECTOR(1536))
- metadata (JSONB)
- created_at (TIMESTAMP)
- Indexes: HNSW on embedding (m=16, ef_construction=64)
```

### flashcards Table
```sql
- id (UUID, primary key)
- session_id (UUID, foreign key)
- question (TEXT)
- answer (TEXT)
- topic (TEXT)
- created_at (TIMESTAMP)
```

### quiz_questions Table
```sql
- id (UUID, primary key)
- session_id (UUID, foreign key)
- question (TEXT)
- options (JSONB: array of 4 strings)
- correct_index (INTEGER: 0-3)
- created_at (TIMESTAMP)
```

### chat_history Table
```sql
- id (UUID, primary key)
- session_id (UUID, foreign key)
- role (TEXT: user | assistant)
- content (TEXT)
- created_at (TIMESTAMP)
```

---

## 🎯 Key Design Patterns

### 1. Async/Await Throughout
All database and API operations are async-first:
```python
async def process_video(request: VideoRequest):
    await youtube_service.validate_url()
    await chunking_service.split_text()
    await embedding_service.store_vectors()
```

### 2. Service Layer Abstraction
Routes don't access database directly - use services:
```python
# ✅ Good
context = await rag_service.retrieve(session_id)

# ❌ Bad (doesn't happen)
chunks = await db_pool.fetch("SELECT * FROM document_chunks")
```

### 3. Request/Response Models
Pydantic v2 for validation and documentation:
```python
class SessionResponse(BaseModel):
    id: UUID
    source_type: str
    status: str
    chunk_count: int
    created_at: datetime
```

### 4. Custom Exceptions
Structured error handling with HTTP status codes:
```python
raise SessionNotFound(f"Session {session_id} not found")  # 404
raise ValidationError("Invalid file format")               # 422
raise AIServiceError("OpenAI API error")                   # 503
```

### 5. Environment Configuration
All secrets from environment, no hardcoding:
```python
api_key = settings.openai_api_key  # From .env
database_url = settings.database_url
```

### 6. Structured Logging
Loguru for readable, trackable logs:
```python
logger.info("Processing video: {}", video_id)
logger.error("Failed to embed chunks: {}", str(e), exc_info=True)
```

---

## 🚀 Running Examples

### Start Application

```bash
# Terminal 1: Backend
cd backend
source venv/bin/activate
uvicorn main:app --reload

# Terminal 2: Frontend  
cd frontend
npm run dev
```

### API Calls Examples

```bash
# Process YouTube video
curl -X POST http://localhost:8000/api/v1/videos/process-video \
  -H "Content-Type: application/json" \
  -d '{"url": "https://youtube.com/watch?v=..."}'

# Generate flashcards
curl -X POST http://localhost:8000/api/v1/flashcards/generate \
  -H "Content-Type: application/json" \
  -d '{"session_id": "123e4567-e89b-12d3-a456-426614174000", "count": 10}'

# Chat streaming (Server-Sent Events)
curl -X POST http://localhost:8000/api/v1/chat/message \
  -H "Content-Type: application/json" \
  -d '{"session_id": "...", "message": "What is photosynthesis?"}' \
  --stream
```

---

## 📦 Deployment Structure

### Development
- Host machine runs both backend and frontend
- Local PostgreSQL database
- Hot reload enabled

### Docker
- PostgreSQL container (pgvector image)
- Backend FastAPI container
- Frontend Next.js container (optional)
- Shared network for container communication

### Production
- Vercel: Next.js frontend (automatic deployment)
- Railway/Render: FastAPI backend
- Supabase/Railway: Managed PostgreSQL
- Environment variables per platform

---

## 🔒 Security Considerations

1. **Environment Variables**: All secrets in .env
2. **CORS Configuration**: Limited to trusted origins
3. **Rate Limiting**: Default 1000 req/min per IP
4. **Input Validation**: Pydantic models enforce types
5. **SQL Injection**: asyncpg parameterized queries
6. **Error Handling**: No sensitive data in error responses
7. **HTTPS**: Required in production

---

## 📈 Scalability Architecture

### Horizontal Scaling
- Stateless API (can run multiple instances)
- Load balancer distributes requests
- Shared PostgreSQL backend

### Vertical Scaling
- Increase database connection pool
- More worker processes in FastAPI
- Larger file upload limits

### Optimization Opportunities
- Redis caching for embeddings
- Asynchronous task queue (Celery)
- CDN for frontend assets
- Database query optimization
- Batch processing for embeddings

---

## 🧪 Testing Structure

### Unit Tests
- Test services in isolation
- Mock OpenAI API, database
- Focus on business logic

### Integration Tests
- Test API endpoints end-to-end
- Use test database
- Verify data persistence

### Load Testing
- Test concurrent requests
- Database connection pooling
- API rate limiting

---

## 📚 File Naming Conventions

- **Modules**: `snake_case.py`
- **Classes**: `PascalCase`
- **Functions/Methods**: `snake_case()`
- **Constants**: `UPPER_SNAKE_CASE`
- **Routes**: `routes_domain.py` (e.g., routes_video.py)
- **Services**: `domain_service.py` (e.g., youtube_service.py)

---

## 🔄 Development Workflow

1. Create feature branch
2. Update `.env` if needed
3. Implement in services layer
4. Add routes in API layer  
5. Update database migrations if needed
6. Test locally
7. Commit with clear messages
8. Push and create PR

---

**Project Architecture Version 1.0** ✅
