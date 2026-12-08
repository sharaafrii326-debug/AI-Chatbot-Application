# Nova AI — Chatbot Application

A responsive, web-based AI chatbot built with Python, Flask, HTML, CSS, JavaScript and the Gemini API.

## Features

- AI-generated answers through Gemini
- Conversation context for follow-up questions
- Clear/reset conversation
- Typing indicator and loading state
- Input validation and API error handling
- Responsive dark interface
- API key stored on the backend in an environment file

## Project structure

```text
ai-chatbot-application/
├── app.py
├── chatbot.py
├── llm_handler.py
├── memory.py
├── requirements.txt
├── .env.example
├── README.md
├── frontend/
│   ├── index.html
│   ├── style.css
│   └── script.js
└── tests/
    └── test_questions.md
```

## Setup (Windows PowerShell)

1. Install Python 3.10 or later.
2. Open PowerShell inside this project folder.
3. Create a virtual environment:

   ```powershell
   py -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```

4. Install dependencies:

   ```powershell
   python -m pip install -r requirements.txt
   ```

5. Copy `.env.example` to `.env`:

   ```powershell
   Copy-Item .env.example .env
   ```

6. Create a Gemini API key in [Google AI Studio](https://aistudio.google.com/app/apikey). Paste it into `.env` as the value of `GEMINI_API_KEY`.

7. Start the Flask application:

   ```powershell
   python app.py
   ```

8. Open `http://127.0.0.1:5000` in your browser.

## Important security notes

- Never paste your API key into `script.js`, HTML, or CSS.
- Never upload `.env` to GitHub.
- For a public deployment, use a production WSGI server and configure environment variables through the hosting provider.
- This demo stores conversations in server memory. They are cleared when the server restarts and are not shared between server processes. Use a database for persistent multi-user history.

## API

- `POST /api/chat` — sends a message and returns an AI response.
- `POST /api/clear` — clears one session's conversation history.
- `GET /health` — basic server health check.

## Test plan

See `tests/test_questions.md`. Run the test cases manually and record PASS/FAIL results.

## Model

The default model is `gemini-3.8-flash`. You can change it using `GEMINI_MODEL` in `.env` if a different model is available to your API key.
