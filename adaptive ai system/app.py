
import os
import streamlit as st

from backend.resume_parser import extract_text_from_pdf
from backend.skill_extractor import extract_skills
from backend.question_generator import (
    generate_interview_questions,
    load_question_bank
)
from backend.answer_evaluator import evaluate_answer


# -----------------------------
# Page Configuration
# -----------------------------
st.set_page_config(
    page_title="Adaptive AI Interview System",
    page_icon="🤖",
    layout="wide"
)


# -----------------------------
# Application Title
# -----------------------------
st.title("🤖 Adaptive AI Interview Preparation System")

st.write(
    "Upload your resume, select your target job role, "
    "choose a topic, and practise interview questions."
)


# -----------------------------
# Initialize Session State
# -----------------------------
if "generated_questions" not in st.session_state:
    st.session_state["generated_questions"] = []

if "evaluation_results" not in st.session_state:
    st.session_state["evaluation_results"] = {}


# -----------------------------
# Resume Upload
# -----------------------------
st.subheader("📄 Upload Your Resume")

uploaded_file = st.file_uploader(
    "Upload your Resume (PDF)",
    type=["pdf"],
    key="resume_upload"
)

resume_text = ""
skills = []

if uploaded_file is not None:

    os.makedirs("uploads", exist_ok=True)

    pdf_path = "uploads/resume.pdf"

    with open(pdf_path, "wb") as file:
        file.write(uploaded_file.getbuffer())

    st.success("Resume uploaded successfully!")

    # Extract Resume Text
    resume_text = extract_text_from_pdf(pdf_path)

    st.subheader("📋 Extracted Resume Text")

    if resume_text:
        st.text_area(
            "Resume Content",
            resume_text,
            height=300,
            key="resume_content"
        )
    else:
        st.warning(
            "No text could be extracted from this PDF. "
            "The resume may be image-based or scanned."
        )

    # Skill Extraction
    st.subheader("🛠️ Extracted Skills")

    if resume_text:
        skills = extract_skills(resume_text)

        if skills:
            st.write(", ".join(skills))
        else:
            st.warning(
                "No predefined technical skills were detected."
            )

    else:
        st.info(
            "Skills cannot be extracted because no resume text "
            "was detected."
        )


# -----------------------------
# Target Job Role
# -----------------------------
st.subheader("🎯 Target Job Role")

target_role = st.selectbox(
    "Select the role you are preparing for:",
    [
        "Data Scientist",
        "Machine Learning Engineer",
        "AI Engineer",
        "Data Analyst",
        "Software Engineer"
    ],
    key="target_role"
)


# -----------------------------
# Candidate Profile
# -----------------------------
st.subheader("👤 Candidate Profile")

candidate_profile = {
    "target_role": target_role,
    "skills": skills
}

st.write(
    "**Target Role:**",
    candidate_profile["target_role"]
)

if uploaded_file is not None:
    if resume_text:
        st.write("**Resume Status:** ✅ Successfully processed")
    else:
        st.write("**Resume Status:** ⚠️ No text extracted from PDF")
else:
    st.write("**Resume Status:** Not uploaded")


# -----------------------------
# Load Available Topics
# -----------------------------
st.subheader("📚 Select Interview Topic")

try:
    question_bank = load_question_bank()

    available_topics = sorted({
        str(question.get("topic", "")).strip()
        for question in question_bank
        if isinstance(question, dict)
        and question.get("topic")
    })

except Exception as error:
    available_topics = []
    st.error(f"Unable to load question bank: {error}")


# -----------------------------
# Interview Practice
# -----------------------------
st.subheader("🎯 Interview Question Practice")

st.write(
    "Choose a specific topic and difficulty. "
    "Questions will be selected only from your chosen topic."
)

if available_topics:

    selected_topic = st.selectbox(
        "Select Interview Topic:",
        available_topics,
        key="interview_topic"
    )

    difficulty = st.selectbox(
        "Select Interview Difficulty:",
        ["Easy", "Medium", "Hard"],
        key="interview_difficulty"
    )

    question_count = st.selectbox(
        "Number of Questions:",
        [5, 10, 15],
        key="question_count"
    )

    if st.button(
        "Generate Interview Questions",
        key="generate_questions"
    ):

        with st.spinner(
            "Loading questions from the local question bank..."
        ):

            questions = generate_interview_questions(
                skills=skills,
                role=target_role,
                topic=selected_topic,
                difficulty=difficulty,
                count=question_count
            )

        if isinstance(questions, str):

            st.warning(questions)

            st.session_state["generated_questions"] = []
            st.session_state["evaluation_results"] = {}

        elif not questions:

            st.warning(
                "No questions are available for this selection. "
                "Try another topic or difficulty."
            )

            st.session_state["generated_questions"] = []
            st.session_state["evaluation_results"] = {}

        else:

            st.session_state["generated_questions"] = questions
            st.session_state["evaluation_results"] = {}

            st.success(
                "Interview questions loaded successfully!"
            )


# -----------------------------
# Display Questions and Evaluate Answers
# -----------------------------
if st.session_state["generated_questions"]:

    st.divider()

    st.markdown("## 📝 Your Interview Questions")

    for index, question in enumerate(
        st.session_state["generated_questions"]
    ):

        question_id = question.get("id", index)
        result_key = str(question_id)

        with st.container(border=True):

            st.markdown(f"### Question {index + 1}")

            st.caption(
                f"Topic: {question.get('topic', 'N/A')} | "
                f"Difficulty: {question.get('difficulty', 'N/A')}"
            )

            st.write(question["question"])

            student_answer = st.text_area(
                "Write your answer:",
                key=f"answer_{result_key}",
                height=150,
                placeholder="Type your interview answer here..."
            )

            if st.button(
                f"Submit & Evaluate Answer {index + 1}",
                key=f"evaluate_{result_key}"
            ):

                if not student_answer.strip():

                    st.warning(
                        "Please write your answer before submitting."
                    )

                else:

                    with st.spinner("Evaluating your answer..."):

                        result = evaluate_answer(
                            question=question["question"],
                            student_answer=student_answer,
                            expected_answer=question["expected_answer"],
                            keywords=question["keywords"]
                        )

                    st.session_state["evaluation_results"][
                        result_key
                    ] = result

                    st.success("Answer evaluated successfully!")


            # Display Evaluation Result
            if result_key in st.session_state["evaluation_results"]:

                result = st.session_state[
                    "evaluation_results"
                ][result_key]

                st.divider()

                st.markdown("#### 📊 Evaluation Result")

                col1, col2 = st.columns(2)

                with col1:
                    st.metric(
                        "Your Score",
                        f"{result['score']}/10"
                    )

                with col2:
                    st.metric(
                        "Performance Rating",
                        result["rating"]
                    )

                st.markdown("**Feedback:**")
                st.write(result["feedback"])

                st.markdown("**Matched Keywords:**")
                matched = result.get("matched_keywords", [])

                if matched:
                    st.write(", ".join(matched))
                else:
                    st.write("No matching keywords found.")

                st.markdown("**Missing Keywords:**")
                missing = result.get("missing_keywords", [])

                if missing:
                    st.write(", ".join(missing))
                else:
                    st.write("No missing keywords.")

                with st.expander("View Suggested Answer"):
                    st.write(result["suggested_answer"])

else:
    if available_topics:
        st.info(
            "Select your topic and difficulty, then generate "
            "questions to start your interview practice."
        )
    else:
        st.error(
            "No topics found. Please check your "
            "interview_questions.json file."
        )
