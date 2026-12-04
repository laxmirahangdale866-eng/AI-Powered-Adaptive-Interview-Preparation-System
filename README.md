# 🤖 Adaptive AI Interview Preparation System

\<p align="center">   An AI-powered platform that helps students and job seekers prepare for technical interviews through resume analysis, skill extraction, personalized question selection, answer evaluation, and adaptive learning. \</p>

\<p align="center">   \<img src="[https://img.shields.io/badge/Python-3.10%2B-blue?logo=python](https://img.shields.io/badge/Python-3.10%2B-blue?logo=python)" />   \<img src="[https://img.shields.io/badge/Frontend-Streamlit-FF4B4B?logo=streamlit](https://img.shields.io/badge/Frontend-Streamlit-FF4B4B?logo=streamlit)" />   \<img src="[https://img.shields.io/badge/AI-Gemini-4285F4?logo=google](https://img.shields.io/badge/AI-Gemini-4285F4?logo=google)" />   \<img src="[https://img.shields.io/badge/Project-AI%20Based-purple](https://img.shields.io/badge/Project-AI%20Based-purple)" /> \</p>

---

## 📌 About the Project

The **Adaptive AI Interview Preparation System** is an intelligent interview preparation platform designed to help candidates improve their technical knowledge and interview performance.

The application analyzes uploaded resumes, identifies technical skills, provides relevant interview questions, evaluates candidate answers, and generates feedback to help candidates understand their strengths and weaknesses.

The system integrates Google's Gemini Large Language Model (LLM) for generative AI capabilities where connected.

## 🎯 Objectives

- Automate resume text extraction.
- Identify technical skills from resumes.
- Provide role-based interview questions.
- Support different question difficulty levels.
- Evaluate candidate answers.
- Provide scores and constructive feedback.
- Identify weak technical areas.
- Support personalized interview preparation.

## ✨ Key Features

### 1. Resume Upload and Analysis

- Upload resumes in PDF format.
- Extract resume text automatically.
- Process candidate information.

### 2. Skill Extraction

- Identify technical skills from resume content.
- Detect skills such as Python, Java, SQL and Machine Learning.
- Use extracted skills to support personalized preparation.

### 3. AI Integration – Gemini LLM

- Integrate Google's Gemini API.
- Generate natural-language responses.
- Support AI-based analysis and feedback where connected.

### 4. Interview Question Generator

- Generate or select questions based on job role.
- Filter questions by technical topic.
- Support Easy, Medium and Hard difficulty levels.
- Randomize question selection.

### 5. Answer Evaluator

- Evaluate candidate responses.
- Assess technical correctness and relevance.
- Provide scores and feedback.
- Identify missing concepts and improvement areas.

### 6. Adaptive Learning

- Identify candidate strengths and weaknesses.
- Support difficulty adjustment based on performance.
- Recommend additional practice for weak topics.

## 🛠️ Technology Stack

| Technology        | Purpose                    |
| ----------------- | -------------------------- |
| Python            | Application logic          |
| Streamlit         | Web interface              |
| Google Gemini API | LLM integration            |
| PyMuPDF           | PDF resume extraction      |
| JSON              | Interview question storage |
| NLP techniques    | Text and skill processing  |
| Pandas            | Data processing, if used   |
| Plotly            | Visualization, if used     |

## 🏗️ Project Architecture

```text
Adaptive-AI-Interview-Preparation-System/
│
├── app.py
│
├── backend/
│   ├── resume_parser.py
│   ├── skill_extractor.py
│   ├── llm.py
│   ├── question_generator.py
│   ├── answer_evaluator.py
│   ├── adaptive_logic.py
│   ├── adaptive_evaluator.py
│   └── rag.py
│
├── data/
│   └── interview_questions.json
│
├── uploads/
│
├── database/
│   └── database.py
│
├── requirements.txt
├── .env
├── .gitignore
└── README.md
```

*Note: Adjust the folder structure according to the actual files in your repository.*

## 🔄 Application Workflow

1. Candidate uploads a PDF resume.
2. Resume parser extracts text.
3. Skill extractor identifies technical skills.
4. Candidate selects an interview role and preferences.
5. Question generator selects relevant interview questions.
6. Candidate submits answers.
7. Answer evaluator processes the responses.
8. Evaluation results and feedback are displayed.
9. Performance information can guide future practice through adaptive logic.

## ⚙️ Installation and Setup

### Prerequisites

- Python 3.10 or later.
- Git.
- Visual Studio Code or another Python IDE.
- Gemini API key for Gemini-powered functionality.

### Step 1: Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/Adaptive-AI-Interview-Preparation-System.git
```

### Step 2: Navigate to the project

```bash
cd Adaptive-AI-Interview-Preparation-System
```

### Step 3: Create a virtual environment

```bash
python -m venv venv
```

### Step 4: Activate the environment

**Windows:**

```bash
venv\Scripts\activate
```

**Linux/macOS:**

```bash
source venv/bin/activate
```

### Step 5: Install dependencies

```bash
pip install -r requirements.txt
```

### Step 6: Configure API key

Create a `.env` file in the root directory.

```env
GEMINI_API_KEY=your_gemini_api_key
```

Replace the placeholder with your actual API key.

Never upload your `.env` file to GitHub.

### Step 7: Run the application

```bash
streamlit run app.py
```

The application will open in your browser.

## 📂 Question Bank Format

Interview questions are stored in JSON format.

Example:

```json
[
  {
    "role": "Data Analyst",
    "topic": "Python",
    "difficulty": "Easy",
    "question": "What is Python?"
  },
  {
    "role": "Data Analyst",
    "topic": "SQL",
    "difficulty": "Medium",
    "question": "Explain SQL JOIN operations."
  }
]
```

## 📊 Expected Results

The application is designed to provide:

- Resume text extraction.
- Technical skill identification.
- Role-based interview questions.
- Answer evaluation.
- Performance scores.
- Improvement feedback.
- Personalized practice recommendations.

## 🚀 Future Enhancements

- Voice-based mock interviews.
- Real-time interview simulation.
- Advanced resume matching.
- Improved semantic answer evaluation.
- Performance analytics dashboard.
- User authentication and interview history.
- More technical domains and question banks.

## 💡 Advantages

- Reduces manual interview preparation.
- Provides personalized practice.
- Helps identify knowledge gaps.
- Provides immediate evaluation feedback.
- Combines structured question selection with generative AI capabilities.
- Offers an interactive preparation experience.

## 🎓 Project Information

**Project Name:** Adaptive AI Interview Preparation System

**Domain:** Artificial Intelligence and Generative AI

**Frontend:** Streamlit

**Backend:** Application processing modules

**LLM:** Google Gemini API

**Language:** Python

## 👩‍💻 Author

**Developed as an AI-based academic project.**

---

⭐ If you find this project useful, consider giving the repository a star!

