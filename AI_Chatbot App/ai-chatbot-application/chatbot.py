from llm_handler import generate_response

SYSTEM_PROMPT = """
You are a helpful, friendly AI assistant.
Answer clearly, accurately, and politely.
Use the conversation history to understand follow-up questions.
If a question is unclear, ask a short clarifying question.
Do not invent facts. If you are unsure, say so.
Use simple language unless the user asks for technical detail.
"""

def get_chatbot_reply(user_message, history):
    """Build the prompt context and request an answer from the language model."""
    if not user_message.strip():
        raise ValueError("Message cannot be empty.")
    return generate_response(
        system_prompt=SYSTEM_PROMPT,
        user_message=user_message,
        history=history
    )
