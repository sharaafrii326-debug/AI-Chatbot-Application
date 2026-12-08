const form = document.getElementById("chat-form");
const input = document.getElementById("message-input");
const messages = document.getElementById("messages");
const welcome = document.getElementById("welcome");
const sendButton = document.getElementById("send-button");
const clearButton = document.getElementById("clear-button");
const newChatButton = document.getElementById("new-chat-button");

let sessionId = localStorage.getItem("nova_session_id") || "";
let busy = false;

function showChat() {
  welcome.style.display = "none";
  messages.style.display = "block";
}

function addMessage(role, text) {
  showChat();
  const row = document.createElement("div");
  row.className = `message ${role}`;
  const avatar = document.createElement("div");
  avatar.className = "avatar";
  avatar.textContent = role === "user" ? "You" : "✦";
  const bubble = document.createElement("div");
  bubble.className = "bubble";
  bubble.textContent = text; // textContent prevents HTML/script injection
  row.append(avatar, bubble);
  messages.appendChild(row);
  window.scrollTo({ top: document.body.scrollHeight, behavior: "smooth" });
  return row;
}

function showTyping() {
  showChat();
  const row = document.createElement("div");
  row.className = "message assistant";
  row.innerHTML = '<div class="avatar">✦</div><div class="bubble typing"><span></span><span></span><span></span></div>';
  messages.appendChild(row);
  window.scrollTo({ top: document.body.scrollHeight, behavior: "smooth" });
  return row;
}

async function sendMessage(message) {
  if (busy || !message.trim()) return;
  busy = true;
  sendButton.disabled = true;
  addMessage("user", message.trim());
  input.value = "";
  input.style.height = "auto";
  const typing = showTyping();

  try {
    const response = await fetch("/api/chat", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ message: message.trim(), session_id: sessionId })
    });
    const data = await response.json();
    typing.remove();
    if (!response.ok) throw new Error(data.error || "Something went wrong.");
    sessionId = data.session_id;
    localStorage.setItem("nova_session_id", sessionId);
    addMessage("assistant", data.reply);
  } catch (error) {
    typing.remove();
    addMessage("assistant", `Error: ${error.message}`);
  } finally {
    busy = false;
    sendButton.disabled = false;
    input.focus();
  }
}

form.addEventListener("submit", (event) => {
  event.preventDefault();
  sendMessage(input.value);
});

input.addEventListener("input", () => {
  input.style.height = "auto";
  input.style.height = `${Math.min(input.scrollHeight, 150)}px`;
});

input.addEventListener("keydown", (event) => {
  if (event.key === "Enter" && !event.shiftKey) {
    event.preventDefault();
    form.requestSubmit();
  }
});

async function clearConversation() {
  if (busy) return;
  try {
    await fetch("/api/clear", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ session_id: sessionId })
    });
  } catch (_) {
    // The interface is still reset locally if the clear request fails.
  }
  messages.replaceChildren();
  messages.style.display = "none";
  welcome.style.display = "block";
  input.value = "";
}

clearButton.addEventListener("click", clearConversation);
newChatButton.addEventListener("click", clearConversation);

document.querySelectorAll(".suggestion").forEach((button) => {
  button.addEventListener("click", () => sendMessage(button.dataset.prompt));
});
