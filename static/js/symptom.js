// All symptom chips
const chips = document.querySelectorAll(".chip");
const selectedBox = document.getElementById("selectedSymptoms");
const searchBox = document.getElementById("searchBox");
const analyzeBtn = document.getElementById("analyzeBtn");

let selectedSymptoms = [];

// ------------------------------
// Select / Remove Symptoms
// ------------------------------

chips.forEach(chip => {

    chip.addEventListener("click", () => {

        const symptom = chip.dataset.value;

        if (selectedSymptoms.includes(symptom)) {

            selectedSymptoms = selectedSymptoms.filter(s => s !== symptom);
            chip.classList.remove("active");

        } else {

            selectedSymptoms.push(symptom);
            chip.classList.add("active");

        }

        displaySelected();

    });

});

// ------------------------------
// Display Selected Symptoms
// ------------------------------

function displaySelected() {

    selectedBox.innerHTML = "";

    selectedSymptoms.forEach(symptom => {

        const tag = document.createElement("div");
        tag.className = "selected-chip";

        tag.innerHTML = `
            ${symptom.replaceAll("_"," ")}
            <span class="remove">&times;</span>
        `;

        tag.querySelector(".remove").onclick = () => {

            selectedSymptoms = selectedSymptoms.filter(s => s !== symptom);

            chips.forEach(chip => {
                if (chip.dataset.value === symptom) {
                    chip.classList.remove("active");
                }
            });

            displaySelected();

        };

        selectedBox.appendChild(tag);

    });

}

// ------------------------------
// Search Symptoms
// ------------------------------

searchBox.addEventListener("keyup", function () {

    const value = this.value.toLowerCase();

    chips.forEach(chip => {

        if (chip.innerText.toLowerCase().includes(value)) {
            chip.style.display = "inline-block";
        } else {
            chip.style.display = "none";
        }

    });

});

// ------------------------------
// Analyze
// ------------------------------

analyzeBtn.addEventListener("click", function () {

    if (selectedSymptoms.length === 0) {
        alert("Please select at least one symptom.");
        return;
    }

    const params = new URLSearchParams();

    selectedSymptoms.forEach(symptom => {
        params.append("symptoms", symptom);
    });

    window.location.href = "/report?" + params.toString();

});