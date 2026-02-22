# 🚀 Developer Checklist - LearnMind AI

Complete checklist for developers setting up and working with LearnMind AI.

## 📋 Pre-Launch Checklist

### Environment Setup
- [ ] Clone repository: `git clone ...`
- [ ] Copy `.env.example` to `.env` in backend folder
- [ ] Add `OPENAI_API_KEY` from OpenAI dashboard
- [ ] Verify Python 3.11+ installed: `python --version`
- [ ] Verify Node.js 18+ installed: `node --version`
- [ ] Install Docker and Docker Compose

### Initial Setup  
- [ ] Install backend dependencies: `cd backend && pip install -r requirements.txt`
- [ ] Install frontend dependencies: `cd frontend && npm install`
- [ ] Start Docker containers: `docker-compose up`
- [ ] Wait for database to initialize (~30 seconds)
- [ ] Verify backend health: `curl http://localhost:8000/health`
- [ ] Open frontend: `http://localhost:3000`

### First Run
- [ ] Create a test session by uploading a YouTube video
- [ ] Verify video processing in backend logs
- [ ] Generate flashcards from processed video
- [ ] Verify flashcards appear in frontend
- [ ] Test quiz generation
- [ ] Test chat with SSE streaming
- [ ] Check all API endpoints in Swagger: `http://localhost:8000/api/v1/docs`

---

## 🏗️ Development Workflow

### Starting Development
```bash
# Terminal 1: Backend
cd backend
source venv/bin/activate  # Windows: venv\Scripts\activate
uvicorn main:app --reload

# Terminal 2: Frontend  
cd frontend
npm run dev

# Or use make command
make dev
```

### Code Quality Before Commit
- [ ] Run tests: `make test`
- [ ] Format code: `make format`
- [ ] Lint code: `make lint`
- [ ] Type check: `make type-check`
- [ ] No console warnings/errors
- [ ] All tests passing

### Git Workflow
- [ ] Create feature branch: `git checkout -b feature/my-feature`
- [ ] Make changes with meaningful commits
- [ ] Push to branch: `git push origin feature/my-feature`
- [ ] Create Pull Request
- [ ] Wait for review and CI/CD

---

## 📝 Adding New Features

### Adding a New API Endpoint

1. **Create Model** (if needed)
   - Add to `models/new_model.py`
   - Use Pydantic v2 with proper validation
   - Include docstrings

2. **Create Service** (if needed)
   - Add to `services/new_service.py`
   - Make all functions async
   - Add comprehensive logging
   - Include error handling

3. **Create Route**
   - Add to `api/routes_new.py`
   - Import router into `main.py`
   - Add router to app.include_router()
   - Include proper status codes and responses

4. **Test**
   - Add tests to `tests/test_routes.py`
   - Test success path
   - Test error cases
   - Verify status codes

### Adding Database Table

1. **Create Migration**
   - Add SQL to `db/migrations/XXX_description.sql`
   - Include constraints and indexes
   - Add comments explaining table

2. **Update postgres.py**
   - Add async CRUD functions
   - Use parameterized queries
   - Add comprehensive logging

3. **Create Model**
   - Add to `models/table_model.py`
   - Define Pydantic classes

4. **Update Services**
   - Use new database functions
   - Add error handling

---

## 🔍 Debugging

### Backend Debugging

```python
# Add debugging
logger.debug("Variable value: {}", variable)
logger.error("Error occurred: {}", str(e), exc_info=True)

# Check logs
tail -f backend/logs/app.log

# Database queries
docker-compose exec postgres psql -U learnmind learnmind_db
SELECT * FROM sessions;
```

### Frontend Debugging

```javascript
// React DevTools
// - Check component state
// - Inspect component props
// - Monitor re-renders

// Browser console
console.log('value:', value);
console.error('error:', error);

// Network tab
// - Monitor API calls
// - Check request/response
// - View status codes
```

### Docker Debugging

```bash
# View logs
docker-compose logs -f backend
docker-compose logs -f postgres

# Shell into container
docker-compose exec backend bash
docker-compose exec postgres psql -U learnmind learnmind_db

# Check network
docker-compose ps
docker network ls
```

---

## 🧪 Testing

### Unit Tests

```bash
# Run all tests
pytest

# Run specific test file
pytest tests/test_services.py

# Run with coverage
pytest --cov=services --cov=api

# Watch mode
pytest-watch -- --cov
```

### Integration Tests

```bash
# Test API endpoints directly
curl -X GET http://localhost:8000/api/v1/health

# Test with data
curl -X POST http://localhost:8000/api/v1/flashcards/generate \
  -H "Content-Type: application/json" \
  -d '{"session_id": "...", "count": 5}'
```

### Load Testing

```bash
# Using Apache Bench
ab -n 1000 -c 10 http://localhost:8000/health

# Using wrk
wrk -t12 -c400 -d30s http://localhost:8000/health
```

---

## 📦 Dependencies

### Adding Python Package

```bash
cd backend
pip install new-package
pip freeze > requirements.txt
```

### Adding Node Package

```bash
cd frontend
npm install new-package
```

### Updating Dependencies

```bash
# Python
pip list --outdated
pip install --upgrade package-name

# Node
npm outdated
npm update package-name
```

---

## 🚀 Deployment Workflow

### Before Deployment

- [ ] All tests passing: `make test`
- [ ] Code formatted: `make format`
- [ ] No lint errors: `make lint`
- [ ] Type checking passes: `make type-check`
- [ ] Update version numbers
- [ ] Update CHANGELOG.md
- [ ] Documentation up-to-date

### Deploying to Production

#### Frontend (Vercel)
```bash
git push origin main  # Automatic deployment
# Check deployment status on vercel.com
```

#### Backend (Railway/Render)
1. Push to GitHub
2. Deployment automatically triggered
3. Monitor logs on platform
4. Test endpoints after deployment

### Post-Deployment

- [ ] Test all endpoints
- [ ] Check health endpoints
- [ ] Monitor logs for errors
- [ ] Verify database connectivity
- [ ] Test API rate limiting
- [ ] Monitor resource usage

---

## 🔐 Security Checklist

### Code Review
- [ ] No hardcoded secrets (api keys, passwords)
- [ ] Input validation on all endpoints
- [ ] SQL injection protection (parameterized queries)
- [ ] CORS properly configured
- [ ] Rate limiting enabled
- [ ] Error messages don't leak internals

### Dependencies
- [ ] No known vulnerabilities: `audit pip`
- [ ] Dependencies up-to-date
- [ ] Pinned versions in requirements.txt

### Database
- [ ] Passwords changed from defaults
- [ ] Database backups configured
- [ ] Access control set up
- [ ] SSL/TLS enabled for connections

### Secrets
- [ ] Environment variables used
- [ ] Secrets not in git
- [ ] Secrets rotated periodically
- [ ] API keys have rate limits

---

## 📝 Logging Best Practices

### When to Log

✅ **Log these:**
- Application startup/shutdown
- API request summary
- Database operations
- External API calls
- Errors with full context
- Performance metrics
- User actions

❌ **Don't log these:**
- Sensitive data (passwords, tokens, PII)
- Too much debug info in production
- Same message repeatedly
- Irrelevant stack traces

### Log Format

```python
# Good logging
logger.info("Processing video: {}", video_id)
logger.warning("Transcript unavailable: {}", reason)
logger.error("Database error: {}", str(e), exc_info=True)

# Bad logging
logger.info("Something happened")  # Too vague
logger.info(str(object))  # Unreadable
```

---

## 🔄 Common Tasks

### Resetting Database

```bash
# Graceful reset
docker-compose down -v
docker-compose up

# Full reset
docker system prune -a  # WARNING: removes all images
```

### Checking API Health

```bash
# Basic health
curl http://localhost:8000/health

# API health with details
curl http://localhost:8000/api/v1/health | jq

# Database connectivity
docker-compose exec postgres pg_isready
```

### Viewing Logs

```bash
# Backend logs
docker-compose logs -f backend

# Database logs
docker-compose logs -f postgres

# All logs
docker-compose logs -f

# Specific time period
docker-compose logs --since 10m backend
```

### Database Operations

```bash
# Connect to database
docker-compose exec postgres psql -U learnmind learnmind_db

# View tables
\dt

# Query data
SELECT * FROM sessions LIMIT 5;

# Check database size
SELECT pg_database.datname, pg_size_pretty(pg_database_size(pg_database.datname)) 
FROM pg_database;
```

---

## 🎯 Performance Optimization Tips

### Database
- [ ] Add indexes for frequently queried columns
- [ ] Use EXPLAIN ANALYZE for slow queries
- [ ] Monitor connection pool size
- [ ] Enable query caching where appropriate

### API
- [ ] Implement response caching
- [ ] Use pagination for large result sets
- [ ] Batch requests where possible
- [ ] Monitor API response times

### Frontend
- [ ] Code-split components
- [ ] Lazy load images
- [ ] Use production builds
- [ ] Monitor Core Web Vitals

---

## 📚 Documentation Workflow

When adding features, update:

- [ ] Code docstrings
- [ ] API endpoint comments
- [ ] README.md if public-facing
- [ ] This checklist if new process
- [ ] CHANGELOG.md for releases
- [ ] Architecture docs if design changes

---

## 🆘 Getting Help

### Quick Reference
1. Check [SETUP.md](SETUP.md) for common issues
2. Review [PROJECT_STRUCTURE.md](PROJECT_STRUCTURE.md) for architecture
3. Look at existing code for examples
4. Check API docs at `/api/v1/docs`
5. Review log files for error details

### Common Issues

**Port already in use**
```bash
# Find process
lsof -i :8000

# Kill it
kill -9 PID
```

**Database connection failed**
```bash
# Check if running
docker-compose ps

# Restart database
docker-compose restart postgres
```

**Module not found**
```bash
# Ensure venv activated
source venv/bin/activate

# Reinstall dependencies
pip install -r requirements.txt
```

---

## ✨ Pro Tips

1. Use `make dev` instead of running commands manually
2. Keep browser DevTools open for frontend debugging
3. Use `logger.debug()` during development
4. Commit frequently with clear messages
5. Run tests before pushing
6. Read error messages carefully - they're informative
7. Use git branches for experimental features
8. Keep .env.example updated
9. Document complex algorithms
10. Ask for code review before merging

---

## 📞 Support Resources

- **FastAPI Docs**: https://fastapi.tiangolo.com/
- **Next.js Docs**: https://nextjs.org/docs
- **PostgreSQL Docs**: https://www.postgresql.org/docs/
- **pgvector Docs**: https://github.com/pgvector/pgvector
- **OpenAI API**: https://platform.openai.com/docs
- **Python Async**: https://docs.python.org/3/library/asyncio.html

---

**Last Updated**: 2024
**Status**: ✅ Complete

Keep this checklist handy during development!
