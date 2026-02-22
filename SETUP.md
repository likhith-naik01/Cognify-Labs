# LearnMind AI - Complete Setup Guide

Comprehensive guide to set up the LearnMind AI project locally or for deployment.

## 📋 Table of Contents

1. [Local Development Setup](#local-development-setup)
2. [Docker Setup](#docker-setup)
3. [Environment Variables](#environment-variables)
4. [Running the Application](#running-the-application)
5. [Deployment](#deployment)
6. [Troubleshooting](#troubleshooting)

---

## 🏠 Local Development Setup

### Prerequisites

Before starting, ensure you have:

- **Python 3.11+** - [Download](https://www.python.org/downloads/)
- **Node.js 18+** - [Download](https://nodejs.org/)
- **PostgreSQL 13+** with pgvector - [Download](https://www.postgresql.org/)
- **Git** - [Download](https://git-scm.com/)
- **OpenAI API Key** - [Get one](https://platform.openai.com/api-keys)

### Step 1: Clone Repository

```bash
git clone https://github.com/yourusername/learnmind-ai.git
cd learnmind-ai
```

### Step 2: Install Backend Dependencies

```bash
cd backend

# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### Step 3: Install Frontend Dependencies

```bash
cd frontend
npm install
```

### Step 4: Setup PostgreSQL Database

#### Using Docker (Recommended for Development)

```bash
# Start PostgreSQL with pgvector
docker run --name learnmind-postgres \
  -e POSTGRES_USER=learnmind \
  -e POSTGRES_PASSWORD=learnmind_dev \
  -e POSTGRES_DB=learnmind_db \
  -p 5432:5432 \
  -v postgres_data:/var/lib/postgresql/data \
  pgvector/pgvector:pg16
```

#### Manual Installation

1. Install PostgreSQL 13+
2. Create database:
   ```sql
   CREATE DATABASE learnmind_db;
   ```
3. Install pgvector:
   ```sql
   CREATE EXTENSION IF NOT EXISTS vector;
   ```

### Step 5: Configure Environment Variables

#### Backend (.env)

```bash
cd backend
cp .env.example .env
```

Edit `backend/.env`:

```env
# ─────────────────────────────────────────────────────────────────
# OpenAI Configuration
# ─────────────────────────────────────────────────────────────────
OPENAI_API_KEY=sk-your-actual-key-here
OPENAI_MODEL=gpt-4-turbo-preview
EMBEDDING_MODEL=text-embedding-3-small

# ─────────────────────────────────────────────────────────────────
# Database Configuration
# ─────────────────────────────────────────────────────────────────
DATABASE_URL=postgresql+asyncpg://learnmind:learnmind_dev@localhost:5432/learnmind_db

# ─────────────────────────────────────────────────────────────────
# Application Settings
# ─────────────────────────────────────────────────────────────────
ENVIRONMENT=development
DEBUG=true
LOG_LEVEL=INFO
API_V1_PREFIX=/api/v1

# ─────────────────────────────────────────────────────────────────
# CORS
# ─────────────────────────────────────────────────────────────────
CORS_ORIGINS=http://localhost:3000,http://localhost:8000

# ─────────────────────────────────────────────────────────────────
# File Upload
# ─────────────────────────────────────────────────────────────────
MAX_FILE_SIZE_MB=100
CHUNK_SIZE=800
CHUNK_OVERLAP=150
```

#### Frontend (.env.local)

```bash
cd frontend
cat > .env.local << EOF
NEXT_PUBLIC_API_URL=http://localhost:8000/api/v1
NEXT_PUBLIC_APP_NAME=LearnMind AI
EOF
```

### Step 6: Initialize Database

```bash
cd backend

# Run migrations manually (if auto-migration didn't work)
python << 'EOF'
import asyncio
from core.database import init_db

asyncio.run(init_db())
EOF
```

---

## 🐳 Docker Setup

### Using Docker Compose (Easiest)

```bash
# From project root
docker-compose up -d
```

This will start:
- PostgreSQL database on `localhost:5432`
- FastAPI backend on `localhost:8000`
- pgAdmin on `localhost:5050` (admin/admin)

### Individual Docker Containers

#### Build Backend Image

```bash
cd backend
docker build -t learnmind-backend .
```

#### Run Backend Container

```bash
docker run -p 8000:8000 \
  -e DATABASE_URL=postgresql+asyncpg://user:pass@postgres:5432/learnmind_db \
  -e OPENAI_API_KEY=sk-your-key \
  learnmind-backend
```

### Docker Compose Commands

```bash
# Start all services
docker-compose up -d

# View logs
docker-compose logs -f backend
docker-compose logs -f postgres

# Stop all services
docker-compose down

# Stop and remove volumes (DESTRUCTIVE)
docker-compose down -v

# Access database shell
docker-compose exec postgres psql -U learnmind learnmind_db

# Access backend shell
docker-compose exec backend bash
```

---

## 🔐 Environment Variables Reference

### Backend (.env)

| Variable | Default | Description |
|----------|---------|-------------|
| `OPENAI_API_KEY` | Required | Your OpenAI API key |
| `OPENAI_MODEL` | `gpt-4-turbo-preview` | GPT model for generation |
| `EMBEDDING_MODEL` | `text-embedding-3-small` | Model for embeddings |
| `DATABASE_URL` | Required | PostgreSQL connection string |
| `ENVIRONMENT` | `development` | App environment |
| `DEBUG` | `true` | Enable debug mode |
| `LOG_LEVEL` | `INFO` | Logging level |
| `API_V1_PREFIX` | `/api/v1` | API route prefix |
| `CORS_ORIGINS` | `http://localhost:3000` | Allowed CORS origins |
| `MAX_FILE_SIZE_MB` | `100` | Max upload size |
| `CHUNK_SIZE` | `800` | Text chunk size |
| `CHUNK_OVERLAP` | `150` | Chunk overlap |
| `TOP_K_CHUNKS` | `5` | Top chunks to retrieve |
| `MAX_FLASHCARDS` | `100` | Max flashcards per session |
| `MAX_QUIZ_QUESTIONS` | `20` | Max quiz questions |

### Frontend (.env.local)

| Variable | Description |
|----------|-------------|
| `NEXT_PUBLIC_API_URL` | Backend API base URL |
| `NEXT_PUBLIC_APP_NAME` | App display name |

---

## 🚀 Running the Application

### Option 1: Development (Separate Terminal Windows)

#### Terminal 1 - Backend

```bash
cd backend
source venv/bin/activate  # Windows: venv\Scripts\activate
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

Backend runs on: `http://localhost:8000`
API Docs: `http://localhost:8000/api/v1/docs`

#### Terminal 2 - Frontend

```bash
cd frontend
npm run dev
```

Frontend runs on: `http://localhost:3000`

### Option 2: Using Make (Single Command)

```bash
make dev
```

This starts both servers in parallel.

### Option 3: Using Docker Compose

```bash
docker-compose up
```

All services start automatically.

### Accessing the Application

- **Frontend**: http://localhost:3000
- **Backend API**: http://localhost:8000
- **API Documentation**: http://localhost:8000/api/v1/docs
- **pgAdmin (Database UI)**: http://localhost:5050
  - Email: `admin@learnmind.com`
  - Password: `admin`

---

## 🌐 Deployment

### Vercel (Frontend)

1. **Connect Repository**
   - Go to [vercel.com](https://vercel.com)
   - Click "New Project"
   - Connect your GitHub repository

2. **Configure Environment**
   - Set `NEXT_PUBLIC_API_URL` to your backend domain
   - Example: `https://api.yourdomain.com/api/v1`

3. **Deploy**
   - Vercel automatically deploys on push to main

### Railway or Render (Backend)

#### Railway

1. **Connect Repository**
   - Go to [railway.app](https://railway.app)
   - Click "New Project"
   - Select "GitHub Repo"

2. **Configure Environment**
   - Go to Variables tab
   - Add all environment variables from `.env`
   - especially `OPENAI_API_KEY`, `DATABASE_URL`

3. **Deploy**
   - Railway automatically deploys on commit

#### Render

1. **Create New Web Service**
   - Go to [render.com](https://render.com)
   - Click "New +" → "Web Service"
   - Connect your GitHub repository

2. **Configure**
   - Runtime: Python 3.11
   - Build command: `pip install -r requirements.txt`
   - Start command: `gunicorn -w 4 -k uvicorn.workers.UvicornWorker main:app`

3. **Environment Variables**
   - Add from `.env`

### Docker Hub Deployment

```bash
# Build image
docker build -t yourusername/learnmind-backend .

# Login to Docker Hub
docker login

# Push image
docker push yourusername/learnmind-backend

# Pull and run
docker run -p 8000:8000 \
  -e DATABASE_URL=... \
  -e OPENAI_API_KEY=... \
  yourusername/learnmind-backend
```

### Production Checklist

- [ ] Enable HTTPS/SSL
- [ ] Set `DEBUG=false` in backend
- [ ] Use production database (Supabase, Vercel Postgres)
- [ ] Configure CORS for frontend domain only
- [ ] Set up monitoring/logging (Sentry, LogRocket)
- [ ] Enable rate limiting
- [ ] Backup database regularly
- [ ] Update OpenAI model if needed
- [ ] Test all endpoints after deployment
- [ ] Set up CI/CD pipeline

---

## 🐛 Troubleshooting

### Database Connection Issues

**Error**: `could not connect to server: Connection refused`

**Solutions**:
1. Verify PostgreSQL is running: `psql -U postgres`
2. Check DATABASE_URL in `.env`
3. Verify port 5432 is accessible
4. If using Docker: `docker-compose logs postgres`

### OpenAI API Errors

**Error**: `Error 401 - Invalid API key`

**Solutions**:
1. Verify `OPENAI_API_KEY` is correct
2. Check key hasn't expired on openai.com
3. Ensure it's in `.env` in backend folder (not frontend)

**Error**: `Error 429 - Rate limit exceeded`

**Solutions**:
1. Wait and retry
2. Upgrade OpenAI account plan
3. Implement backoff in code

### Port Already in Use

**Error**: `Address already in use`

**Solutions**:
```bash
# Find process using port
lsof -i :8000
lsof -i :3000

# Kill process
kill -9 <PID>

# Or use different port
uvicorn main:app --port 8001
```

### Connection Timeout

**Error**: `urllib3.exceptions.ConnectTimeoutError`

**Solutions**:
1. Check internet connection
2. Verify API endpoint is accessible
3. Check firewall settings
4. Increase timeout values

### Module Not Found

**Error**: `ModuleNotFoundError: No module named 'fastapi'`

**Solutions**:
```bash
# Ensure virtual environment is activated
source venv/bin/activate  # Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### Database Migrations Failed

**Error**: `relation "sessions" does not exist`

**Solutions**:
1. Manually run migrations:
   ```sql
   psql -U learnmind -d learnmind_db -f backend/db/migrations/001_init.sql
   psql -U learnmind -d learnmind_db -f backend/db/migrations/002_vector.sql
   ```

2. Or restart application to trigger auto-migration

### pgvector Extension Missing

**Error**: `ERROR: extension "vector" does not exist`

**Solutions**:
1. Install pgvector extension:
   ```sql
   CREATE EXTENSION IF NOT EXISTS vector;
   ```

2. If using Docker, pgvector is already installed in `pgvector/pgvector:pg16` image

---

## 📚 Additional Resources

- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [Next.js Documentation](https://nextjs.org/docs)
- [PostgreSQL Documentation](https://www.postgresql.org/docs/)
- [pgvector GitHub](https://github.com/pgvector/pgvector)
- [OpenAI API Docs](https://platform.openai.com/docs)

## 💡 Tips & Best Practices

1. **Always use virtual environments** for Python
2. **Never commit `.env` files** to git
3. **Test locally before deploying** to production
4. **Keep dependencies updated**: `pip list --outdated`
5. **Monitor API usage** to avoid unexpected costs
6. **Use development/staging environment** for testing
7. **Implement proper logging** for debugging
8. **Regular database backups** for production
9. **Use environment-specific configs** (dev, staging, prod)
10. **Document all custom configurations**

---

## 🆘 Need Help?

If you encounter issues:

1. Check the logs:
   ```bash
   # Backend logs
   tail -f backend/logs/app.log
   
   # Docker logs
   docker-compose logs -f backend
   ```

2. Review this guide's troubleshooting section

3. Check official documentation for used libraries

4. Open an issue on GitHub with:
   - Error message
   - Steps to reproduce
   - Your environment (OS, Python version, etc.)
   - Relevant logs

---

**Happy Learning! 🚀**
