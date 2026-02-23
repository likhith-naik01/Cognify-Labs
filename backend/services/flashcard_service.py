from typing import List, Dict, Any
from uuid import UUID
import json
from openai import AsyncOpenAI
from loguru import logger

from core.config import settings
from db import postgres

client = AsyncOpenAI(api_key=settings.openai_api_key, base_url=settings.openai_base_url)


async def generate(context: str, count: int = 10) -> List[Dict[str, Any]]:
    """
    Generate flashcards - with fallback to demo if OpenAI fails
    """
    try:
        count = min(count, settings.max_flashcards)
        
        prompt = f"""Based on the following content, generate exactly {count} flashcards.

CONTENT:
{context}

Generate flashcards that cover the most important concepts and key facts from this content. Each flashcard must have:
- "question": A clear, specific question
- "answer": A concise, accurate answer (1-2 sentences)
- "topic": A single word or short phrase categorizing the subject

Return a JSON array with exactly {count} objects matching this structure. Return ONLY valid JSON, no other text."""

        logger.info(f"Generating {count} flashcards via OpenAI")
        
        try:
            response = await client.chat.completions.create(
                model=settings.openai_model,
                messages=[
                    {
                        "role": "system",
                        "content": "You are an expert study material creator. Generate high-quality educational flashcards. Return ONLY valid JSON, no markdown or other text."
                    },
                    {
                        "role": "user",
                        "content": prompt
                    }
                ],
                response_format={"type": "json_object"},
                temperature=0.7,
                top_p=1.0
            )
            
            try:
                content = response.choices[0].message.content
                response_data = json.loads(content)
                
                # Handle different JSON response structures
                if isinstance(response_data, dict):
                    if "flashcards" in response_data:
                        cards = response_data["flashcards"]
                    else:
                        cards = list(response_data.values()) if response_data else []
                elif isinstance(response_data, list):
                    cards = response_data
                else:
                    cards = []
                
                logger.info(f"Generated {len(cards)} flashcards via OpenAI")
                return cards[:count]
            except json.JSONDecodeError as je:
                logger.warning(f"JSON parse error in flashcard generation: {str(je)}")
                raise
        except Exception as e:
            logger.warning(f"OpenAI call failed for flashcards: {str(e)}, using demo")
            raise  # Fall through to demo
            
    except Exception as e:
        logger.info(f"Creating demo flashcards (error: {str(e)})")
        # Return demo flashcards
        demo_flashcards = [
            {"question": "What is spaced repetition?", "answer": "A learning technique where study sessions are distributed over time at increasing intervals to optimize memory retention.", "topic": "Learning"},
            {"question": "How do flashcards help learning?", "answer": "Flashcards enable active recall practice, one of the most effective memory techniques. Testing yourself strengthens memory more than passive reading.", "topic": "Flashcards"},
            {"question": "What is the testing effect?", "answer": "The testing effect is a cognitive phenomenon where retrieving information from memory (via test questions) strengthens that memory more than studying the material.", "topic": "Memory"},
            {"question": "What is interleaving?", "answer": "Interleaving is mixing different types of problems or topics during practice, which improves transfer of knowledge compared to blocked practice.", "topic": "Learning"},
            {"question": "How often should you review flashcards?", "answer": "Review frequency depends on the spacing function in spaced repetition. Generally, items are reviewed the day after learning, then at increasing intervals.", "topic": "Flashcards"},
            {"question": "What is elaboration in learning?", "answer": "Elaboration is connecting new information to existing knowledge by explaining concepts, making comparisons, and relating ideas to prior learning.", "topic": "Learning"},
            {"question": "Why is immediate feedback important?", "answer": "Immediate feedback during learning helps identify knowledge gaps early and reinforces correct information, improving learning outcomes.", "topic": "Assessment"},
            {"question": "What is retrieval practice?", "answer": "Retrieval practice is the act of calling information to mind from memory. Frequent retrieval practice strengthens memory and improves long-term retention.", "topic": "Memory"},
            {"question": "How do quiz questions help learning?", "answer": "Quiz questions provide retrieval practice and identify knowledge gaps. Regular assessment helps learners focus study efforts on weaker areas.", "topic": "Assessment"},
            {"question": "What is the difference between massed and distributed practice?", "answer": "Massed practice involves continuous study of one topic, while distributed practice spreads learning over time. Distributed practice improves long-term retention.", "topic": "Learning"}
        ]
        return demo_flashcards[:count]
        
        try:
            content = response.choices[0].message.content
            response_data = json.loads(content)
            
            # Handle different JSON response structures
            if isinstance(response_data, dict):
                if "flashcards" in response_data:
                    cards = response_data["flashcards"]
                else:
                    cards = list(response_data.values()) if response_data else []
            elif isinstance(response_data, list):
                cards = response_data
            else:
                cards = []
            
            # Ensure we have the requested format
            formatted_cards = []
            for card in cards:
                if isinstance(card, dict) and "question" in card and "answer" in card:
                    formatted_cards.append({
                        "question": card["question"],
                        "answer": card["answer"],
                        "topic": card.get("topic", "General")
                    })
            
            cards = formatted_cards[:count]
            logger.info(f"Generated {len(cards)} flashcards")
            return cards
            
        except json.JSONDecodeError as e:
            logger.error(f"Failed to parse flashcard JSON: {str(e)}")
            return []
            
    except Exception as e:
        logger.error(f"Failed to generate flashcards: {str(e)}")
        raise ValueError(f"Failed to generate flashcards: {str(e)}")


async def validate_json(data: str) -> List[Dict[str, Any]]:
    """Validate flashcard JSON"""
    try:
        return json.loads(data)
    except json.JSONDecodeError:
        logger.error("Invalid flashcard JSON")
        return []


async def save(session_id: UUID, flashcards: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """Save flashcards to database"""
    try:
        saved = await postgres.save_flashcards(session_id, flashcards)
        logger.info(f"Saved {len(saved)} flashcards")
        return saved
    except Exception as e:
        logger.error(f"Failed to save flashcards: {str(e)}")
        raise ValueError(f"Failed to save flashcards: {str(e)}")


async def get_by_session(session_id: UUID) -> List[Dict[str, Any]]:
    """Get flashcards by session ID"""
    try:
        cards = await postgres.get_flashcards_by_session(session_id)
        logger.info(f"Retrieved {len(cards)} flashcards for session {session_id}")
        return cards
    except Exception as e:
        logger.error(f"Failed to get flashcards: {str(e)}")
        raise ValueError(f"Failed to get flashcards: {str(e)}")
