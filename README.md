# Simple AI Chatbot (Backend + Frontend)

## What this is
A minimal full-stack Python chatbot you can run locally. It includes:
- Flask backend (`backend/app.py`) with a `/chat` endpoint.
- A single-file frontend (`backend/static/index.html`) which talks to the backend.
- Optional OpenAI integration: set the environment variable `OPENAI_API_KEY` to use OpenAI's Chat API. If not set, a simple rule-based fallback assistant will be used.

## How to run

1. Make sure you have Python 3.10+ installed.
2. Open a terminal in the `backend` folder.
3. (Optional) Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate    # macOS / Linux
   venv\Scripts\activate     # Windows (PowerShell)
   ```
4. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
5. (Optional) To enable OpenAI usage, set your API key:
   ```bash
   export OPENAI_API_KEY="sk-..."
   # on Windows PowerShell:
   # $env:OPENAI_API_KEY = "sk-..."
   ```
   Optionally set `OPENAI_MODEL` environment variable (default `gpt-4o-mini`).
6. Run the backend:
   ```bash
   python app.py
   ```
7. Open your browser at `http://localhost:5000` and chat!

## Notes
- If you don't set `OPENAI_API_KEY`, the app uses a safe local fallback.
- This project is intentionally simple so you can expand it (add user auth, database, or richer frontend).

