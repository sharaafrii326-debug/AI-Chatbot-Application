import os
import requests
from dotenv import load_dotenv

load_dotenv()

GEMINI_API_URL = "https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent"

def generate_response(system_prompt, user_message, history):
    """
    Sends the system instruction, recent conversation and new message to Gemini.
    The API key stays on the backend and is never sent to the browser.
    """
    api_key = os.getenv("GEMINI_API_KEY")
    model = os.getenv("GEMINI_MODEL", "gemini-3.8-flash")

    if not api_key:
        raise RuntimeError("Gemini API key is missing. Add GEMINI_API_KEY to your .env file.")

    contents = []
    for item in history:
        role = item.get("role")
        text = item.get("content", "")
        if role in ("user", "model") and text:
            contents.append({"role": role, "parts": [{"text": text}]})

    contents.append({"role": "user", "parts": [{"text": user_message}]})

    payload = {
        "system_instruction": {"parts": [{"text": system_prompt}]},
        "contents": contents,
        "generationConfig": {
            "temperature": 0.7,
            "maxOutputTokens": 1200
        }
    }

    response = requests.post(
        GEMINI_API_URL.format(model=model),
        headers={
            "Content-Type": "application/json",
            "x-goog-api-key": api_key
        },
        json=payload,
        timeout=45
    )

    if response.status_code == 400:
        raise RuntimeError("The AI service rejected the request. Check your model settings or message.")
    if response.status_code == 401 or response.status_code == 403:
        raise RuntimeError("Gemini API authentication failed. Check that your API key is valid.")
    if response.status_code == 429:
        raise RuntimeError("The AI service is receiving too many requests. Please wait and try again.")
    response.raise_for_status()

    data = response.json()
    candidates = data.get("candidates", [])
    if not candidates:
        raise RuntimeError("The AI service returned no response. Please try another question.")

    parts = candidates[0].get("content", {}).get("parts", [])
    answer = "\n".join(part.get("text", "") for part in parts if part.get("text"))
    if not answer.strip():
        raise RuntimeError("The AI service returned an empty response.")
    return answer.strip()
