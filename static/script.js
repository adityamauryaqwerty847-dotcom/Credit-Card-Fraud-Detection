const featuresGrid = document.getElementById("featuresGrid");

for (let i = 1; i <= 28; i++) {
    const label = document.createElement("label");
    label.innerHTML = `
        V${i}
        <input type="number" name="V${i}" id="V${i}" value="0" step="any">
    `;
    featuresGrid.appendChild(label);
}

const demoValues = {
    V1: 2.4, V2: -0.3, V3: 0.7, V4: -2.0,
    V5: 0.4, V6: -0.2, V7: 0.8, V8: -0.1,
    V9: 0.5, V10: 1.7, V11: -0.4, V12: 0.3,
    V13: -0.6, V14: -1.5, V15: 0.2, V16: 0.1,
    V17: 0.4, V18: -0.2, V19: 0.1, V20: 0.2,
    V21: -0.1, V22: 0.3, V23: 0.1, V24: -0.2,
    V25: 0.2, V26: 0.1, V27: 0.0, V28: 0.2
};

function loadDemo() {
    document.getElementById("Time").value = 36000;
    document.getElementById("Amount").value = 120.50;

    for (let i = 1; i <= 28; i++) {
        document.getElementById(`V${i}`).value = demoValues[`V${i}`] ?? 0;
    }
}

document.getElementById("demoBtn").addEventListener("click", loadDemo);

document.getElementById("fraudForm").addEventListener("submit", async (event) => {
    event.preventDefault();

    const result = document.getElementById("result");
    const error = document.getElementById("error");
    const loading = document.getElementById("loading");

    result.classList.add("hidden");
    error.classList.add("hidden");
    loading.classList.remove("hidden");

    const payload = {
        Time: document.getElementById("Time").value,
        Amount: document.getElementById("Amount").value
    };

    for (let i = 1; i <= 28; i++) {
        payload[`V${i}`] = document.getElementById(`V${i}`).value;
    }

    try {
        const response = await fetch("/predict", {
            method: "POST",
            headers: {"Content-Type": "application/json"},
            body: JSON.stringify(payload)
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.error || "Prediction failed.");
        }

        document.getElementById("resultText").textContent = data.result;
        document.getElementById("riskText").textContent = `Risk level: ${data.risk_level}`;
        document.getElementById("probability").textContent = `${data.fraud_probability}%`;

        const icon = document.getElementById("resultIcon");
        if (data.prediction === 1) {
            icon.textContent = "!";
            icon.style.background = "#401b25";
            icon.style.color = "#ff8b9e";
        } else {
            icon.textContent = "✓";
            icon.style.background = "#123a35";
            icon.style.color = "#58e1a4";
        }

        result.classList.remove("hidden");
    } catch (err) {
        error.textContent = err.message;
        error.classList.remove("hidden");
    } finally {
        loading.classList.add("hidden");
    }
});

loadDemo();
