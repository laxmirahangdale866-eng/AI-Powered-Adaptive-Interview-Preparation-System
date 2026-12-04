
import streamlit as st
import pandas as pd


# -----------------------------
# Page Configuration
# -----------------------------
st.set_page_config(
    page_title="Performance Dashboard",
    page_icon="📊",
    layout="wide"
)


# -----------------------------
# Dashboard Title
# -----------------------------
st.title("📊 Interview Performance Dashboard")

st.write(
    "Track your interview performance, "
    "scores, strengths and areas for improvement."
)


# -----------------------------
# Retrieve Evaluation Results
# -----------------------------
if "evaluation_results" not in st.session_state:
    st.session_state["evaluation_results"] = {}

if "generated_questions" not in st.session_state:
    st.session_state["generated_questions"] = []

results = st.session_state["evaluation_results"]
questions = st.session_state["generated_questions"]


# -----------------------------
# Check Available Results
# -----------------------------
if not results:

    st.info(
        "No evaluation data available yet. "
        "Go to the Interview Practice page, "
        "answer some questions and evaluate them first."
    )

    st.stop()


# -----------------------------
# Prepare Performance Data
# -----------------------------
performance_data = []

for index, question in enumerate(questions):

    question_id = question.get("id", index)
    result_key = str(question_id)

    if result_key in results:

        result = results[result_key]

        performance_data.append({
            "Question": f"Question {index + 1}",
            "Topic": question.get("topic", "Unknown"),
            "Difficulty": question.get("difficulty", "Unknown"),
            "Score": result.get("score", 0),
            "Rating": result.get("rating", "N/A")
        })


if not performance_data:

    st.warning("No matching evaluation records were found.")
    st.stop()


df = pd.DataFrame(performance_data)


# -----------------------------
# Calculate Statistics
# -----------------------------
total_attempted = len(df)

average_score = df["Score"].mean()

highest_score = df["Score"].max()

lowest_score = df["Score"].min()


# -----------------------------
# Performance Metrics
# -----------------------------
st.subheader("📌 Overall Performance")

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Questions Attempted",
    total_attempted
)

col2.metric(
    "Average Score",
    f"{average_score:.1f}/10"
)

col3.metric(
    "Highest Score",
    f"{highest_score}/10"
)

col4.metric(
    "Lowest Score",
    f"{lowest_score}/10"
)


st.divider()


# -----------------------------
# Topic-wise Performance
# -----------------------------
st.subheader("📚 Topic-wise Performance")

topic_performance = (
    df.groupby("Topic")["Score"]
    .mean()
    .reset_index()
)

topic_performance["Score"] = (
    topic_performance["Score"].round(2)
)

st.bar_chart(
    topic_performance,
    x="Topic",
    y="Score"
)


# -----------------------------
# Strong and Weak Topics
# -----------------------------
st.subheader("💡 Strengths and Improvements")

col1, col2 = st.columns(2)

if not topic_performance.empty:

    strongest_topic = topic_performance.loc[
        topic_performance["Score"].idxmax()
    ]

    weakest_topic = topic_performance.loc[
        topic_performance["Score"].idxmin()
    ]

    with col1:
        st.success(
            f"Strongest Topic: {strongest_topic['Topic']}"
        )
        st.write(
            f"Average Score: {strongest_topic['Score']}/10"
        )

    with col2:
        st.warning(
            f"Needs Improvement: {weakest_topic['Topic']}"
        )
        st.write(
            f"Average Score: {weakest_topic['Score']}/10"
        )


# -----------------------------
# Question-wise Performance
# -----------------------------
st.divider()

st.subheader("📈 Question-wise Performance")

st.line_chart(
    df,
    x="Question",
    y="Score"
)


# -----------------------------
# Evaluation History
# -----------------------------
st.subheader("📋 Evaluation Details")

st.dataframe(
    df,
    use_container_width=True,
    hide_index=True
)


# -----------------------------
# Performance Recommendation
# -----------------------------
st.divider()

st.subheader("🎯 Preparation Recommendation")

if average_score >= 8:
    st.success(
        "Your current performance is strong. "
        "Practise harder questions to improve further."
    )

elif average_score >= 5:
    st.info(
        "Your performance is moderate. "
        "Revise topics where your scores are lower."
    )

else:
    st.warning(
        "You need more practice. "
        "Review fundamental concepts and attempt questions again."
    )
