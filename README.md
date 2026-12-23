# StudySense — AI Exam Revision Assistant

StudySense is a lightweight web application that helps engineering students turn lengthy PDF lecture notes or pasted text into concise exam summaries and interactive multiple-choice quizzes.

## Features
- **PDF & Text Input:** Upload a `.pdf` file of lecture notes or paste text directly.
- **Exam Summary:** Automatically extracts 5 concise, easy-to-remember bullet points.
- **Interactive MCQ Quiz:** Generates a 5-question multiple-choice quiz with instant scoring and brief explanations for each answer.
- **Input Validation & Error Handling:** Handles invalid file types, empty/unreadable inputs, and trims long documents to keep responses fast.

## Tech Stack
- **Backend:** Python, Flask, `pypdf`
- **AI Integration:** Google Gemini API (`google-genai`, `gemini-3.5-flash-lite`)
- **Frontend:** HTML, CSS, JavaScript
- **Tools:** Git, GitHub, VS Code

## Project Structure
```text
studysense/
├── app.py
├── requirements.txt
├── .env.example
├── .gitignore
└── templates/
    └── index.html
