const chatBox = document.getElementById("chatBox");
const userInput = document.getElementById("userInput");

// Send message function
async function sendMessage() {
    const message = userInput.value.trim();
    if (message === "") return;

    // Show user message
    addMessage(message, "user");
    userInput.value = "";

    try {
        const res = await fetch("/ask", {   // ✅ updated to relative path
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({ user_input: message })
        });

        const data = await res.json();

        // Show bot response
        addMessage(data.reply || "No response", "bot");

    } catch (error) {
        addMessage("Error connecting to server", "bot");
    }
}

// Add message to UI
function addMessage(text, sender) {
    const msgDiv = document.createElement("div");
    msgDiv.classList.add("message", sender);
    msgDiv.innerText = text;

    chatBox.appendChild(msgDiv);
    chatBox.scrollTop = chatBox.scrollHeight;
}

// ENTER key support
userInput.addEventListener("keypress", function (e) {
    if (e.key === "Enter") {
        sendMessage();
    }
});