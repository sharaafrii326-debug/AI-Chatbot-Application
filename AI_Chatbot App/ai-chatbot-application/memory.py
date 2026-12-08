class ConversationMemory:
    """Simple in-memory conversation store, separated by browser session ID."""

    def __init__(self, max_messages=20):
        self.conversations = {}
        self.max_messages = max_messages

    def get_history(self, session_id):
        return list(self.conversations.get(session_id, []))

    def add_exchange(self, session_id, user_message, assistant_reply):
        history = self.conversations.setdefault(session_id, [])
        history.append({"role": "user", "content": user_message})
        history.append({"role": "model", "content": assistant_reply})
        self.conversations[session_id] = history[-self.max_messages:]

    def clear(self, session_id):
        self.conversations.pop(session_id, None)
