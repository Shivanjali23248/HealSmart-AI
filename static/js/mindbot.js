const chatArea = document.getElementById("chatArea");
const userInput = document.getElementById("userInput");
const sendBtn = document.getElementById("sendBtn");
const micBtn = document.getElementById("micBtn");

function sendMessage() {
    const message = userInput.value.trim();
    if (message === "") return;

    const userDiv = document.createElement("div");
    userDiv.className = "user-message";
    userDiv.innerHTML = message;
    chatArea.appendChild(userDiv);
    userInput.value = "";

    // ===== ITH BADAL KELA =====
    fetch("/get-mind-response", {  // /chat nahi, /get-mind-response
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ message: message })
    })
    .then(response => response.json())
    .then(data => {
        const botDiv = document.createElement("div");
        botDiv.className = "bot-message";
        botDiv.innerHTML = marked.parse(data.response); // reply nahi, response

        chatArea.appendChild(botDiv);
        chatArea.scrollTop = chatArea.scrollHeight;
    })
    .catch(error => {
        console.log(error);
        const botDiv = document.createElement("div");
        botDiv.className = "bot-message";
        botDiv.innerHTML = "⚠ Unable to connect to AI.";
        chatArea.appendChild(botDiv);
    });
}

sendBtn.addEventListener("click", sendMessage);
userInput.addEventListener("keypress", function(e){
    if(e.key==="Enter"){ sendMessage(); }
});

const SpeechRecognition = window.SpeechRecognition || window.webkitSpeechRecognition;
if(SpeechRecognition){
    const recognition = new SpeechRecognition();
    recognition.lang="en-US";
    micBtn.addEventListener("click",()=>{ recognition.start(); });
    recognition.onresult=(event)=>{
        userInput.value=event.results[0][0].transcript;
    };
}