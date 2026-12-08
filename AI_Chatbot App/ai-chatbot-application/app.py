import os
import uuid
from flask import Flask, jsonify, render_template, request
from dotenv import load_dotenv
from chatbot import get_chatbot_reply
from memory import ConversationMemory

load_dotenv()

app = Flask(__name__, template_folder="frontend", static_folder="frontend", static_url_path="/static")
app.config["MAX_CONTENT_LENGTH"] = 1 * 1024 * 1024

memory = ConversationMemory(max_messages=20)

@app.get("/")
def home():
    return render_template("index.html")

@app.post("/api/chat")
def chat():
    data = request.get_json(silent=True) or {}
    message = (data.get("message") or "").strip()
    session_id = (data.get("session_id") or "").strip()

    if not message:
        return jsonify({"error": "Please enter a message."}), 400
    if len(message) > 4000:
        return jsonify({"error": "Message is too long. Please keep it under 4,000 characters."}), 400

    if not session_id:
        session_id = str(uuid.uuid4())

    history = memory.get_history(session_id)
    try:
        reply = get_chatbot_reply(message, history)
        memory.add_exchange(session_id, message, reply)
        return jsonify({"reply": reply, "session_id": session_id})
    except ValueError as exc:
        return jsonify({"error": str(exc)}), 400
    except Exception:
        app.logger.exception("Chat request failed")
        return jsonify({
            "error": "Sorry, I couldn't generate a response right now. Please try again."
        }), 502

@app.post("/api/clear")
def clear_chat():
    data = request.get_json(silent=True) or {}
    session_id = (data.get("session_id") or "").strip()
    if session_id:
        memory.clear(session_id)
    return jsonify({"message": "Conversation cleared."})

@app.get("/health")
def health():
    return jsonify({"status": "ok"})

if __name__ == "__main__":
    app.run(debug=os.getenv("FLASK_DEBUG", "false").lower() == "true")
