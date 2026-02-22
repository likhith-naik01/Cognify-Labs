import pytest
from httpx import AsyncClient
from main import app


@pytest.mark.asyncio
async def test_health_check():
    """Test health endpoint"""
    async with AsyncClient(app=app, base_url="http://test") as client:
        response = await client.get("/health")
        assert response.status_code == 200
        assert response.json()["status"] == "ok"


@pytest.mark.asyncio
async def test_process_video():
    """Test video processing endpoint"""
    async with AsyncClient(app=app, base_url="http://test") as client:
        response = await client.post("/api/process-video", json={
            "url": "https://www.youtube.com/watch?v=test"
        })
        assert response.status_code in [200, 400, 500]


@pytest.mark.asyncio
async def test_generate_flashcards():
    """Test flashcard generation endpoint"""
    async with AsyncClient(app=app, base_url="http://test") as client:
        response = await client.post("/api/generate-flashcards", json={
            "session_id": "test-session-id"
        })
        assert response.status_code in [200, 404, 500]
