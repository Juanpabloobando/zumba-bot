function getUserId() {
  let userId = localStorage.getItem("zumba_user_id");
  if (!userId) {
    userId = "user_" + Math.random().toString(36).substring(2, 12);
    localStorage.setItem("zumba_user_id", userId);
  }
  return userId;
}

async function sendMessage() {
  const input = document.getElementById("user-input");
  const chatBox = document.getElementById("chat-box");
  const userText = input.value.trim();

  if (userText === "") return;

  const userMessage = document.createElement("div");
  userMessage.classList.add("message", "user");
  userMessage.textContent = userText;
  chatBox.appendChild(userMessage);

  input.value = "";

  try {
    const response = await fetch("https://zumba-bot-backend.onrender.com/chat", {
      method: "POST",
      headers: {
        "Content-Type": "application/json"
      },
      body: JSON.stringify({
        text: userText,
        user_id: getUserId()
      })
    });

    const data = await response.json();

    const botMessage = document.createElement("div");
    botMessage.classList.add("message", "bot");
    botMessage.textContent = data.reply;
    chatBox.appendChild(botMessage);

    chatBox.scrollTop = chatBox.scrollHeight;

  } catch (error) {
    const errorMessage = document.createElement("div");
    errorMessage.classList.add("message", "bot");
    errorMessage.textContent = "Error al conectar con el bot.";
    chatBox.appendChild(errorMessage);
  }
}