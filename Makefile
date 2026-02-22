.PHONY: help install dev start stop logs clean test format lint type-check docker-build docker-up docker-down db-init

# ═════════════════════════════════════════════════════════════════════════
# LearnMind AI - Development Makefile
# Common tasks for development and deployment
# ═════════════════════════════════════════════════════════════════════════

help:
	@echo "LearnMind AI - Available Commands"
	@echo ""
	@echo "Development:"
	@echo "  make install        Install all dependencies (backend + frontend)"
	@echo "  make dev            Start development servers (backend + frontend)"
	@echo "  make dev-backend    Start backend development server"
	@echo "  make dev-frontend   Start frontend development server"
	@echo ""
	@echo "Docker:"
	@echo "  make docker-build   Build Docker images"
	@echo "  make docker-up      Start Docker containers"
	@echo "  make docker-down    Stop and remove Docker containers"
	@echo "  make docker-logs    View Docker logs"
	@echo ""
	@echo "Database:"
	@echo "  make db-init        Initialize database migrations"
	@echo "  make db-reset       Reset database (DESTRUCTIVE)"
	@echo ""
	@echo "Quality:"
	@echo "  make test           Run tests"
	@echo "  make format         Format code (black, isort)"
	@echo "  make lint           Check code style (ruff)"
	@echo "  make type-check     Type checking (mypy)"
	@echo ""
	@echo "Utilities:"
	@echo "  make clean          Remove cache and build files"
	@echo "  make logs           View application logs"

# ─────────────────────────────────────────────────────────────────────
# Installation & Setup
# ─────────────────────────────────────────────────────────────────────

install:
	@echo "Installing dependencies..."
	cd backend && pip install -r requirements.txt
	cd frontend && npm install
	@echo "✅ Installation complete"

install-dev:
	@echo "Installing dev dependencies..."
	cd backend && pip install -r requirements.txt -r requirements-dev.txt
	cd frontend && npm install
	@echo "✅ Dev installation complete"

setup:
	@echo "Setting up development environment..."
	cp backend/.env.example backend/.env
	@echo "⚠️  Update backend/.env with your OpenAI API key"
	@echo "✅ Setup complete"

# ─────────────────────────────────────────────────────────────────────
# Development Servers
# ─────────────────────────────────────────────────────────────────────

dev-backend:
	@echo "Starting backend development server..."
	cd backend && uvicorn main:app --reload --host 0.0.0.0 --port 8000

dev-frontend:
	@echo "Starting frontend development server..."
	cd frontend && npm run dev

dev:
	@echo "Starting development servers..."
	@echo "Backend will run on http://localhost:8000"
	@echo "Frontend will run on http://localhost:3000"
	@echo "Starting in parallel..."
	@(cd backend && uvicorn main:app --reload --host 0.0.0.0 --port 8000) & \
	(cd frontend && npm run dev)

# ─────────────────────────────────────────────────────────────────────
# Docker
# ─────────────────────────────────────────────────────────────────────

docker-build:
	@echo "Building Docker images..."
	docker-compose build
	@echo "✅ Build complete"

docker-up:
	@echo "Starting Docker containers..."
	docker-compose up -d
	@echo "✅ Containers started"
	@echo "Backend: http://localhost:8000"
	@echo "API Docs: http://localhost:8000/api/v1/docs"
	@echo "pgAdmin: http://localhost:5050"

docker-down:
	@echo "Stopping Docker containers..."
	docker-compose down
	@echo "✅ Containers stopped"

docker-logs:
	@echo "Backend logs:"
	docker-compose logs -f backend

docker-sh:
	@echo "Opening backend shell..."
	docker-compose exec backend sh

docker-psql:
	@echo "Connecting to PostgreSQL..."
	docker-compose exec postgres psql -U learnmind learnmind_db

# ─────────────────────────────────────────────────────────────────────
# Database
# ─────────────────────────────────────────────────────────────────────

db-init:
	@echo "Initializing database migrations..."
	cd backend && python -c "import asyncpg, asyncio; from core.database import init_db; asyncio.run(init_db())"
	@echo "✅ Migrations complete"

db-reset:
	@echo "⚠️  WARNING: This will delete all data!"
	@read -p "Continue? (y/n) " confirm && \
	if [ "$$confirm" = "y" ]; then \
		docker-compose down -v; \
		docker-compose up -d; \
		@echo "✅ Database reset complete"; \
	else \
		@echo "❌ Cancelled"; \
	fi

# ─────────────────────────────────────────────────────────────────────
# Code Quality
# ─────────────────────────────────────────────────────────────────────

format:
	@echo "Formatting code..."
	cd backend && black . --line-length 100
	cd backend && isort . --profile black
	@echo "✅ Formatting complete"

lint:
	@echo "Linting code..."
	cd backend && ruff check . --fix
	@echo "✅ Linting complete"

type-check:
	@echo "Type checking..."
	cd backend && mypy . --ignore-missing-imports
	@echo "✅ Type check complete"

test:
	@echo "Running tests..."
	cd backend && pytest -v --cov=services --cov=api --cov=db
	@echo "✅ Tests complete"

test-watch:
	@echo "Running tests in watch mode..."
	cd backend && pytest -v --cov=services --cov=api --cov=db --looponfail

# ─────────────────────────────────────────────────────────────────────
# Utilities
# ─────────────────────────────────────────────────────────────────────

clean:
	@echo "Cleaning cache and build files..."
	find backend -type d -name __pycache__ -exec rm -rf {} + 2>/dev/null || true
	find backend -type d -name .pytest_cache -exec rm -rf {} + 2>/dev/null || true
	find backend -type d -name .mypy_cache -exec rm -rf {} + 2>/dev/null || true
	find backend -type f -name "*.pyc" -delete
	find frontend -type d -name node_modules -exec rm -rf {} + 2>/dev/null || true
	find frontend -type d -name .next -exec rm -rf {} + 2>/dev/null || true
	@echo "✅ Cleanup complete"

logs:
	@echo "Backend logs:"
	@tail -f backend/logs/app.log

logs-clear:
	@echo "Clearing logs..."
	@rm -f backend/logs/app.log
	@echo "✅ Logs cleared"

# ─────────────────────────────────────────────────────────────────────
# Info & Status
# ─────────────────────────────────────────────────────────────────────

status:
	@echo "Project Status:"
	@echo "Backend:"
	@  curl -s http://localhost:8000/health | python -m json.tool || echo "Backend not running"
	@echo ""
	@echo "Frontend:"
	@curl -s http://localhost:3000 > /dev/null && echo "Frontend is running" || echo "Frontend not running"
	@echo ""
	@echo "Database:"
	@echo "PostgreSQL running on port 5432"

versions:
	@echo "Python version:"
	@python --version
	@echo ""
	@echo "Node version:"
	@node --version
	@echo ""
	@echo "Docker version:"
	@docker --version
	@echo ""
	@echo "Docker Compose version:"
	@docker-compose --version
