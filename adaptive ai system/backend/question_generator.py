
import json
import random
from pathlib import Path

# Question Bank Location
PROJECT_ROOT = Path(__file__).resolve().parent.parent
QUESTION_BANK_PATH = PROJECT_ROOT / "data" / "interview_questions.json"


# Load Question Bank
def load_question_bank():

    if not QUESTION_BANK_PATH.exists():
        raise FileNotFoundError(
            "interview_questions.json was not found inside the data folder."
        )

    with open(QUESTION_BANK_PATH, "r", encoding="utf-8") as file:
        data = json.load(file)

    if isinstance(data, dict):
        questions = data.get("questions", [])
    elif isinstance(data, list):
        questions = data
    else:
        raise ValueError("Invalid question bank JSON format.")

    if not isinstance(questions, list):
        raise ValueError("'questions' must contain a list.")

    return questions


# Generate Interview Questions
def generate_interview_questions(
    skills,
    role,
    topic,
    difficulty="Medium",
    count=10
):

    questions = load_question_bank()

    selected_questions = [
        q for q in questions
        if isinstance(q, dict)
        and str(q.get("role", "")).strip().lower()
            == str(role).strip().lower()
        and str(q.get("topic", "")).strip().lower()
            == str(topic).strip().lower()
        and str(q.get("difficulty", "")).strip().lower()
            == str(difficulty).strip().lower()
    ]

    random.shuffle(selected_questions)
    selected_questions = selected_questions[:count]

    result = []

    for question in selected_questions:

        result.append({
            "id": question.get("id", ""),
            "role": question.get("role", role),
            "topic": question.get("topic", topic),
            "difficulty": question.get("difficulty", difficulty),
            "importance": question.get("importance", "Medium"),

            # Actual question bank fields
            "question": question.get("question", ""),
            "expected_answer": question.get("model_answer", ""),
            "keywords": question.get("expected_concepts", []),

            # Evaluation information
            "evaluation_rubric": question.get(
                "evaluation_rubric", {}
            ),
            "evaluation_guidance": question.get(
                "evaluation_guidance", ""
            )
        })

    return result
