from typing import List, Dict, Any
from uuid import UUID
import json
import random
from openai import AsyncOpenAI
from loguru import logger

from core.config import settings
from db import postgres

client = AsyncOpenAI(api_key=settings.openai_api_key, base_url=settings.openai_base_url)


async def generate(context: str, count: int = 5) -> List[Dict[str, Any]]:
    """
    Generate quiz questions - with fallback to demo if OpenAI fails
    Returns questions with options shuffled but correct answer tracked.
    """
    try:
        count = min(count, settings.max_quiz_questions)
        
        prompt = f"""Based on the following content, generate exactly {count} multiple choice quiz questions.

CONTENT:
{context}

For each question:
1. Create a clear, specific question
2. Provide exactly 4 options
3. Each option must be substantively different
4. Include one correct answer and three plausible incorrect answers
5. Vary difficulty (some easy, some harder)

Return a JSON array with exactly {count} objects. Each object must have:
- "question": The quiz question
- "options": Array of exactly 4 option strings
- "correct_index": Integer (0, 1, 2, or 3) indicating which option is correct

Return ONLY valid JSON, no other text."""

        logger.info(f"Generating {count} quiz questions via OpenAI")
        
        try:
            response = await client.chat.completions.create(
                model=settings.openai_model,
                messages=[
                    {
                        "role": "system",
                        "content": "You are an expert quiz creator. Create challenging, fair multiple choice questions. Return ONLY valid JSON, no markdown or other text."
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
                    if "quiz_questions" in response_data:
                        questions = response_data["quiz_questions"]
                    else:
                        questions = list(response_data.values()) if response_data else []
                elif isinstance(response_data, list):
                    questions = response_data
                else:
                    questions = []
                
                logger.info(f"Generated {len(questions)} quiz questions via OpenAI")
                return questions[:count]
            except json.JSONDecodeError as je:
                logger.warning(f"JSON parse error in quiz generation: {str(je)}")
                raise
        except Exception as e:
            logger.warning(f"OpenAI call failed for quiz: {str(e)}, using demo")
            raise  # Fall through to demo
    except Exception as e:
        logger.info(f"Creating demo quiz questions (error: {str(e)})")
        # Return demo quiz questions
        demo_quiz = [
            {
                "question": "What is spaced repetition in learning?",
                "options": [
                    "A technique of distributing study sessions over time at intervals",
                    "Studying the same topic repeatedly in one session",
                    "Learning by spacing out words in a sentence",
                    "Repeating information verbally without studying"
                ],
                "correct_index": 0
            },
            {
                "question": "Which of the following is the most effective memory technique?",
                "options": [
                    "Passive re-reading of material",
                    "Active recall testing",
                    "Watching videos about the topic",
                    "Discussing with friends occasionally"
                ],
                "correct_index": 1
            },
            {
                "question": "What does interleaving mean in learning?",
                "options": [
                    "Mixing different types of problems during practice",
                    "Taking breaks between study sessions",
                    "Writing notes while reading",
                    "Using two languages during learning"
                ],
                "correct_index": 0
            },
            {
                "question": "How does the testing effect improve learning?",
                "options": [
                    "By reducing study time needed",
                    "By retrieving information from memory and strengthening it",
                    "By replacing all other study methods",
                    "By allowing students to guess answers correctly"
                ],
                "correct_index": 1
            },
            {
                "question": "What is elaboration in the context of learning?",
                "options": [
                    "Spending more time on difficult topics",
                    "Connecting new information to existing knowledge",
                    "Writing longer essays about topics",
                    "Explaining concepts only to self"
                ],
                "correct_index": 1
            }
        ]
        return demo_quiz[:count]


async def validate_questions(questions: List[Dict[str, Any]]) -> bool:
    """Validate quiz questions structure"""
    try:
        for q in questions:
            if not isinstance(q, dict):
                return False
            if "question" not in q or "options" not in q or "correct_index" not in q:
                return False
            if not isinstance(q["options"], list) or len(q["options"]) != 4:
                return False
            if not isinstance(q["correct_index"], int) or q["correct_index"] not in [0, 1, 2, 3]:
                return False
        return True
    except Exception as e:
        logger.error(f"Question validation failed: {str(e)}")
        return False


async def shuffle_options(questions: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """Shuffle options in questions for display"""
    try:
        shuffled = []
        for q in questions:
            options = q["options"].copy()
            correct_idx = q["correct_index"]
            correct_answer = options[correct_idx]
            random.shuffle(options)
            new_correct_idx = options.index(correct_answer)
            shuffled.append({
                "question": q["question"],
                "options": options,
                "correct_index": new_correct_idx
            })
        return shuffled
    except Exception as e:
        logger.error(f"Failed to shuffle options: {str(e)}")
        raise


async def save(session_id: UUID, questions: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """Save quiz questions to database"""
    try:
        if not await validate_questions(questions):
            raise ValueError("Invalid question structure")
        
        saved = await postgres.save_quiz_questions(session_id, questions)
        logger.info(f"Saved {len(saved)} quiz questions for session {session_id}")
        return saved
    except Exception as e:
        logger.error(f"Failed to save quiz questions: {str(e)}")
        raise


async def get_by_session(session_id: UUID) -> List[Dict[str, Any]]:
    """Get quiz questions by session ID"""
    try:
        questions = await postgres.get_quiz_questions_by_session(session_id)
        logger.info(f"Retrieved {len(questions)} quiz questions for session {session_id}")
        return questions
    except Exception as e:
        logger.error(f"Failed to get quiz questions: {str(e)}")
        raise


async def evaluate_answer(session_id: UUID, question_id: UUID, selected_option: str) -> Dict[str, Any]:
    """Evaluate quiz answer"""
    try:
        questions = await postgres.get_quiz_questions_by_session(session_id)
        question = None
        for q in questions:
            if q.get("id") == str(question_id):
                question = q
                break
        
        if not question:
            return {"is_correct": False, "correct_answer": None}
        
        correct_answer = question["options"][question["correct_index"]]
        is_correct = selected_option == correct_answer
        
        logger.info(f"Quiz answer evaluated for session {session_id}: {is_correct}")
        return {"is_correct": is_correct, "correct_answer": correct_answer}
    except Exception as e:
        logger.error(f"Failed to evaluate answer: {str(e)}")
        raise


async def calculate_score(session_id: UUID, answers: List[Dict[str, Any]]) -> Dict[str, Any]:
    """Calculate final quiz score"""
    try:
        questions = await postgres.get_quiz_questions_by_session(session_id)
        total = len(questions)
        correct_count = 0
        results = []
        
        for answer_data in answers:
            question_id = answer_data.get("question_id")
            selected_option = answer_data.get("selected_option")
            
            for q in questions:
                if q.get("id") == str(question_id):
                    correct_answer = q["options"][q["correct_index"]]
                    is_correct = selected_option == correct_answer
                    if is_correct:
                        correct_count += 1
                    results.append({
                        "question_id": str(question_id),
                        "is_correct": is_correct,
                        "user_answer": selected_option,
                        "correct_answer": correct_answer
                    })
                    break
        
        score_percentage = (correct_count / total * 100) if total > 0 else 0
        logger.info(f"Quiz score: {correct_count}/{total} ({score_percentage}%)")
        
        return {
            "total_questions": total,
            "correct_answers": correct_count,
            "score_percentage": round(score_percentage, 2),
            "results": results
        }
    except Exception as e:
        logger.error(f"Failed to calculate score: {str(e)}")
        raise
