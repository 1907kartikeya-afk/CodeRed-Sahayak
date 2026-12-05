const params = new URLSearchParams(window.location.search);
const slug = params.get("state");

const titleEl = document.getElementById("state-title");
const eyebrowEl = document.getElementById("state-eyebrow");
const pageTitleEl = document.getElementById("page-title");
const chatLog = document.getElementById("chat-log");
const emptyState = document.getElementById("empty-state");
const composer = document.getElementById("composer");
const input = document.getElementById("question-input");
const sendBtn = document.getElementById("send-btn");
const typingNote = document.getElementById("typing-note");

// Tracks the current conversation so follow-up questions have context.
// Starts empty; the backend generates one on the first question and we
// store it here for every question after that. A fresh page load = a
// fresh conversation, which matches "one state page = one chat session".
let conversationId = null;

if (!slug) {
  titleEl.textContent = "No state selected";
  eyebrowEl.textContent = "Error";
} else {
  init();
}

async function init() {
  // Find the display name for this slug from the /states list.
  try {
    const res = await fetch(`${API_BASE_URL}/states`);
    const states = await res.json();
    const match = states.find((s) => s.slug === slug);
    const name = match ? match.name : slug;

    titleEl.textContent = name;
    pageTitleEl.textContent = `${name} -- Scheme Advisor`;
    eyebrowEl.textContent = "State register entry";
  } catch (err) {
    titleEl.textContent = slug;
    eyebrowEl.textContent = "Couldn't reach backend";
  }
}

composer.addEventListener("submit", async (e) => {
  e.preventDefault();
  const question = input.value.trim();
  if (!question) return;

  addMessage("user", question);
  input.value = "";
  setBusy(true);

  try {
    const res = await fetch(`${API_BASE_URL}/states/${encodeURIComponent(slug)}/chat`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ question, conversation_id: conversationId }),
    });

    if (!res.ok) {
      const errBody = await res.json().catch(() => null);
      throw new Error(errBody?.detail || `Server responded with ${res.status}`);
    }

    const data = await res.json();
    conversationId = data.conversation_id;
    addMessage("bot", data.answer, data.grounded, data.sources);
  } catch (err) {
    addMessage("bot", `Something went wrong reaching the advisor: ${err.message}`, false, []);
    console.error(err);
  } finally {
    setBusy(false);
  }
});

function addMessage(role, text, grounded = true, sources = []) {
  if (emptyState) emptyState.remove();

  const wrap = document.createElement("div");
  wrap.className = `msg msg-${role}`;

  const label = document.createElement("div");
  label.className = "msg-label";
  label.textContent = role === "user" ? "You" : "Advisor";
  wrap.appendChild(label);

  const bubble = document.createElement("div");
  bubble.className = "bubble";
  if (role === "bot") {
    bubble.classList.add(grounded ? "grounded" : "not-grounded");
  }
  bubble.textContent = text;
  wrap.appendChild(bubble);

  if (role === "bot" && sources && sources.length > 0) {
    const srcNote = document.createElement("div");
    srcNote.className = "msg-sources";
    srcNote.textContent = "Source: " + sources.map((s) => s.source).join(", ");
    wrap.appendChild(srcNote);
  }

  chatLog.appendChild(wrap);
  chatLog.scrollTop = chatLog.scrollHeight;
}

function setBusy(busy) {
  sendBtn.disabled = busy;
  input.disabled = busy;
  typingNote.style.display = busy ? "block" : "none";
}
