
import re


def normalize_text(text):
    """Convert text into lowercase words for comparison."""

    text = str(text).lower()
    text = re.sub(r"[^a-z0-9\s]", " ", text)
    text = re.sub(r"\s+", " ", text)

    return text.strip()


def evaluate_answer(
    question,
    student_answer,
    expected_answer,
    keywords=None
):
    """Evaluate student answers using reference concepts."""

    if not student_answer or not student_answer.strip():
        return {
            "score": 0,
            "rating": "Not Answered",
            "matched_keywords": [],
            "missing_keywords": keywords or [],
            "feedback": "You have not submitted an answer.",
            "suggested_answer": expected_answer
        }

    student_text = normalize_text(student_answer)

    # Prepare evaluation keywords
    evaluation_keywords = []

    if keywords:
        evaluation_keywords = keywords

    else:
        stop_words = {
            "the", "is", "are", "was", "were", "a", "an",
            "and", "or", "to", "of", "in", "on", "for",
            "with", "by", "as", "it", "this", "that",
            "be", "can", "will", "which", "when", "how"
        }

        reference_words = normalize_text(
            expected_answer
        ).split()

        evaluation_keywords = list(dict.fromkeys([
            word for word in reference_words
            if len(word) > 2 and word not in stop_words
        ]))

    matched_keywords = []
    missing_keywords = []

    for keyword in evaluation_keywords:

        normalized_keyword = normalize_text(keyword)

        if not normalized_keyword:
            continue

        pattern = r"\b" + re.escape(normalized_keyword) + r"\b"

        if re.search(pattern, student_text):
            matched_keywords.append(keyword)
        else:
            missing_keywords.append(keyword)

    total_keywords = len(evaluation_keywords)

    if total_keywords == 0:
        score = 0
    else:
        score = round(
            (len(matched_keywords) / total_keywords) * 10
        )

    # Generate feedback
    if score >= 8:
        rating = "Excellent"
        feedback = (
            "Your answer covers most expected concepts. "
            "Improve it further with relevant examples."
        )

    elif score >= 6:
        rating = "Good"
        feedback = (
            "Your answer includes several important concepts, "
            "but some details are missing."
        )

    elif score >= 4:
        rating = "Needs Improvement"
        feedback = (
            "Your answer covers only some expected concepts. "
            "Review the missing concepts and explain them clearly."
        )

    else:
        rating = "Weak"
        feedback = (
            "Your answer is missing several important concepts. "
            "Study the reference answer and try again."
        )

    return {
        "score": score,
        "rating": rating,
        "matched_keywords": matched_keywords,
        "missing_keywords": missing_keywords,
        "feedback": feedback,
        "suggested_answer": expected_answer
    }
