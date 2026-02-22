import pytest
from services import flashcard_service, quiz_service, chat_service


@pytest.mark.asyncio
async def test_flashcard_generation():
    """Test flashcard generation service"""
    context = "This is a test context about Python programming."
    flashcards = await flashcard_service.generate(context, count=3)
    assert isinstance(flashcards, list)


@pytest.mark.asyncio
async def test_quiz_generation():
    """Test quiz generation service"""
    context = "This is a test context about machine learning."
    questions = await quiz_service.generate(context, count=3)
    assert isinstance(questions, list)


@pytest.mark.asyncio
async def test_chat_stream():
    """Test chat streaming service"""
    context = "Test context"
    message = "What is this about?"
    response = chat_service.stream_response("test-session", message, context)
    assert response is not None
