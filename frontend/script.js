const landing = document.getElementById("landing");
const appContainer = document.getElementById("app-container");
const chatBox = document.getElementById("chat-box");
const userInput = document.getElementById("user-input");
const sendBtn = document.getElementById("send-btn");

// Navigation Logic
function startApp() {
    landing.style.transition = "opacity 0.5s ease";
    landing.style.opacity = "0.3";
    landing.style.filter = "blur(10px)";
    appContainer.classList.remove("hidden");
    setTimeout(() => {
        appContainer.classList.add("visible");
        userInput.focus();
    }, 100);
}

function showLanding() {
    appContainer.classList.remove("visible");
    setTimeout(() => {
        appContainer.classList.add("hidden");
        landing.style.opacity = "1";
        landing.style.filter = "none";
    }, 500);
}

// Session Logic
let sessionId = localStorage.getItem("chat_session_id");
if (!sessionId) {
    sessionId = "session_" + Math.random().toString(36).substr(2, 9);
    localStorage.setItem("chat_session_id", sessionId);
}

function appendMessage(sender, text, emotion = "", risk = "") {
    const messageDiv = document.createElement("div");
    messageDiv.classList.add("message", sender, "fade-in");

    let metaHtml = "";
    if (sender === "bot" && (emotion || risk)) {
        metaHtml = `<div class="meta" style="display: flex; gap: 8px;">
            ${emotion ? `<span class="tag" style="color: #6366f1">Emotion: ${emotion}</span>` : ""}
            ${risk !== "low" && risk ? `<span class="tag" style="color: #ef4444">Risk: ${risk}</span>` : ""}
        </div>`;
    }

    messageDiv.innerHTML = `
        <div class="bubble">${text}</div>
        ${metaHtml}
    `;
    
    chatBox.appendChild(messageDiv);
    chatBox.scrollTop = chatBox.scrollHeight;
}

async function sendMessage() {
    const message = userInput.value.trim();
    if (!message) return;

    appendMessage("user", message);
    userInput.value = "";

    const typingDiv = document.createElement("div");
    typingDiv.classList.add("message", "bot", "fade-in");
    typingDiv.innerHTML = `<div class="bubble"><div class="typing-dot"></div></div>`;
    chatBox.appendChild(typingDiv);
    chatBox.scrollTop = chatBox.scrollHeight;

    try {
        const response = await fetch("http://127.0.0.1:8000/chat", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ message, session_id: sessionId })
        });
        const data = await response.json();
        chatBox.removeChild(typingDiv);
        appendMessage("bot", data.reply, data.emotion, data.risk);
    } catch (error) {
        if (typingDiv.parentNode) chatBox.removeChild(typingDiv);
        appendMessage("bot", "I'm having trouble connecting to my brain right now. Please make sure the server is running!");
    }
}

sendBtn.addEventListener("click", sendMessage);
userInput.addEventListener("keypress", (e) => { if (e.key === "Enter") sendMessage(); });
