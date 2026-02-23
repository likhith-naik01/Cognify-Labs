# 🎓 Cognify Labs

Transform your learning journey with AI-powered content processing. Convert YouTube videos and PDF documents into interactive flashcards, quizzes, and AI-powered study sessions.

![Status](https://img.shields.io/badge/status-production--ready-green)
![Python](https://img.shields.io/badge/python-3.11%2B-blue)
![Node.js](https://img.shields.io/badge/node.js-18%2B-green)
![PostgreSQL](https://img.shields.io/badge/postgresql-13%2B-blue)
![OpenAI](https://img.shields.io/badge/openai-gpt--4-blueviolet)

## ✨ Features

### 📚 Smart Content Processing
- **YouTube Integration**: Automatic transcript fetch with fallback to auto-generated captions
- **PDF Processing**: Extract and structure text from multi-page PDFs
- **Intelligent Chunking**: RecursiveCharacterTextSplitter with automatic deduplication

### 🤖 AI-Powered Generation
- **Flashcard Generation**: GPT-4.1 creates question-answer cards with topics
- **Quiz Creation**: Multiple choice questions with 4 options, server-side answer validation
- **Interactive Chat**: Real-time SSE streaming with RAG context integration

### 🔍 Advanced Search
- **Vector Embeddings**: OpenAI text-embedding-3-small for semantic search
- **pgvector Integration**: HNSW index for sub-millisecond retrieval
- **Context-Aware Responses**: LLM sees relevant chunks, not entire documents

### 🎨 Premium UI/UX
- **Dark Modern Design**: Navy #020817 with glass morphism effects
- **Real-time Feedback**: Streaming responses, loading states, error handling
- **Responsive Layout**: Mobile-first design with TailwindCSS
- **TypeScript Strict Mode**: Type-safe React components

## 🚀 Quick Start

### Prerequisites
- Python 3.11+
- Node.js 18+
- PostgreSQL 13+ (with pgvector)
- OpenAI API key

### Installation (5 minutes)

```bash
# 1. Clone repository
git clone https://github.com/likhith-naik01/Cognify-Labs.git
cd Cognify-Labs

# 2. Copy environment template
cp backend/.env.example backend/.env

# 3. Add your OpenAI API key to backend/.env
# OPENAI_API_KEY=sk-your-key-here

# 4. Start with Docker (easiest)
docker-compose up

# Access:
# • Frontend: http://localhost:3000
# • API: http://localhost:8000/api/v1/docs
# • pgAdmin: http://localhost:5050
```

### Or Local Development

```bash
# Backend
cd backend
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
uvicorn main:app --reload

# Frontend (new terminal)
cd frontend
npm install
npm run dev
```

## 📖 Documentation

- **[Setup Guide](SETUP.md)** - Detailed installation and configuration
- **[Project Structure](PROJECT_STRUCTURE.md)** - Architecture and file organization
- **[Backend README](backend/README.md)** - FastAPI documentation
- **[Frontend README](frontend/README.md)** - Next.js documentation

## 🏗️ Architecture

### Local Development with Docker

```bash
# Clone the repository
git clone <repo-url>
cd learnmind-ai

# Set environment variables
cp backend/.env.example backend/.env
# Edit backend/.env with your OpenAI API key

# Start services
docker-compose up

# Frontend: http://localhost:3000
# Backend API: http://localhost:8000
# API Docs: http://localhost:8000/docs
```

### Manual Setup

**Backend:**
```bash
cd backend
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
uvicorn main:app --reload
```

**Frontend:**
```bash
cd frontend
npm install
npm run dev
```

## API Endpoints

### Video Processing
- `POST /api/process-video` - Process YouTube video

### PDF Processing
- `POST /api/process-pdf` - Upload and process PDF

### Content Generation
- `POST /api/generate-flashcards` - Generate flashcards
- `POST /api/generate-quiz` - Generate quiz questions

### Interactive Features
- `POST /api/chat` - Stream chat responses (SSE)

## Environment Configuration

See `.env.example` files in both `frontend/` and `backend/` directories for required environment variables.

## Testing

```bash
cd backend
pytest tests/
```

## Deployment

See `.github/workflows/deploy.yml` for CI/CD configuration.

## License

MIT
