# AI Assignment Guide - Gemini Tutor

A premium AI-powered tutor designed to guide students through their assignments using the official **Google Gen AI SDK**. Instead of providing direct answers, this assistant helps students think through problems step-by-step, providing hints and highlighting common pitfalls.

## Features

- **Tutor Mentality**: Specifically prompted to guide students rather than just solving the problem.
- **Premium Interface**: A modern, dark-themed dashboard with glassmorphism and high-end typography (Outfit).
- **Gemini 2.5 Flash**: Powered by the official `google-genai` unified SDK for high reliability and performance.
- **Dynamic Guidance**: Structured responses covering problem understanding, approaches, hints, and common mistakes.

## Tech Stack

- **Backend**: Flask (Python)
- **AI Integration**: Official `google-genai` SDK
- **Frontend**: HTML5, Vanilla CSS3 (Custom Design System), JavaScript (Async/Fetch)
- **Configuration**: python-dotenv

## Setup Instructions

1. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

2. **Configure Environment Variables**:
   Create a `.env` file in the root directory and ensure the following keys are present:
   ```env
   GEMINI_API_KEY=your_gemini_api_key_from_google_ai_studio
   FLASK_APP=app.py
   FLASK_ENV=development
   SECRET_KEY=dev_key_for_ai_assignment_guide
   ```

3. **Run the application**:
   ```bash
   python app.py
   ```
   Access the tutor at `http://localhost:5000`.

## License
MIT
