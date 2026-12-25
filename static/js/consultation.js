// ==========================================
// HealSmart AI Consultation
// ==========================================

const userSymptoms = document.getElementById("userSymptoms");
const aiReply = document.getElementById("aiReply");
const sendBtn = document.getElementById("sendBtn");
const micBtn = document.getElementById("micBtn");
const userInput = document.getElementById("userInput");
const chatArea = document.getElementById("chatArea");

console.log("consultation.js loaded");
// Get elements

// ==========================================
// Load Symptoms from Previous Page
// ==========================================

let symptoms =
JSON.parse(localStorage.getItem("selectedSymptoms")) || [];

if(symptoms.length>0){

    userSymptoms.innerHTML =
    "<b>My current symptoms are:</b><br><br>" +
    symptoms.join("<br>");

}else{

    userSymptoms.innerHTML =
    "No symptoms selected.";

}

// ==========================================
// Disease Prediction (Demo)
// Later this will come from AI Model
// ==========================================

let disease = "Osteoarthritis";

aiReply.innerHTML =

`
<h3>Possible Disease</h3>

<p><b>${disease}</b></p>

<br>

<h3>Preliminary Measures</h3>

<ul>

<li>✔ Consult an Orthopedic Specialist.</li>

<li>✔ Avoid heavy exercise.</li>

<li>✔ Take adequate rest.</li>

<li>✔ Apply hot/cold compress.</li>

<li>✔ Maintain healthy body weight.</li>

<li>✔ Gentle stretching and physiotherapy.</li>

<li>✔ Take medicines only if prescribed.</li>

<li>✔ Visit hospital immediately if swelling becomes severe.</li>

</ul>

<br>

<h3>Recommended Next Step</h3>

<p>
Click <b>Find Doctor</b> from the previous page
to book an appointment.
</p>

`;

// ==========================================
// Follow-up Questions
// ==========================================

async function sendQuestion() {

    const question = userInput.value.trim();

    if (question === "") return;

    // User message
    const userMessage = document.createElement("div");

    userMessage.className = "message user";

    userMessage.innerHTML = `
        <i class="fa-solid fa-circle-user"></i>
        <div>
            <p>${question}</p>
        </div>
    `;

    chatArea.appendChild(userMessage);

    userInput.value = "";

    chatArea.scrollTop = chatArea.scrollHeight;

    // Loading message
    const loading = document.createElement("div");

    loading.className = "message ai";

    loading.innerHTML = `
        <i class="fa-solid fa-sparkles"></i>
        <div>
            <p>Thinking...</p>
        </div>
    `;

    chatArea.appendChild(loading);

    chatArea.scrollTop = chatArea.scrollHeight;

    try {

        const response = await fetch("/chat", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                message: question
            })
        });

        const data = await response.json();

        loading.innerHTML = `
            <i class="fa-solid fa-sparkles"></i>
            <div>
                <h3>HealSmart AI</h3>
                <p>${data.reply}</p>
            </div>
        `;

    }
    catch(error){

        loading.innerHTML = `
            <i class="fa-solid fa-triangle-exclamation"></i>
            <div>
                <p>Unable to contact AI.</p>
            </div>
        `;

        console.log(error);
    }

    chatArea.scrollTop = chatArea.scrollHeight;
}
// ===============================
// Send Button
// ===============================

sendBtn.addEventListener("click", () => {
    sendQuestion();
});

// ===============================
// Press Enter
// ===============================

userInput.addEventListener("keydown", (e) => {
    if (e.key === "Enter") {
        e.preventDefault();
        sendQuestion();
    }
});
const SpeechRecognition =
window.SpeechRecognition || window.webkitSpeechRecognition;

if (SpeechRecognition) {

    const recognition = new SpeechRecognition();

    recognition.lang = "en-US";

    recognition.onresult = function(event) {
        userInput.value = event.results[0][0].transcript;
    };

    micBtn.onclick = function() {
        recognition.start();
    };

} else {
    micBtn.style.display = "none";
}