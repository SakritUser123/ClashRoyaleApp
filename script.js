async function fetchPlayerData() {
    const tag = document.getElementById("player-tag").value.trim();
    if (!tag) {
        alert("Please enter a player tag!");
        return;
    }

    try {
        const res = await fetch(`http://127.0.0.1:8000/player-data/${tag}`);
        const data = await res.json();

        const analysisDiv = document.getElementById("analysis");
        const cardsContainer = document.getElementById("cards-container");
        analysisDiv.innerHTML = "";
        cardsContainer.innerHTML = "";

        if (data.error) {
            analysisDiv.innerHTML = `<p style="color:red;">${data.error}</p>`;
            return;
        }

        console.log(data);

        // Show player analysis
        analysisDiv.innerHTML = `
            <p><strong>Win Rate:</strong> ${data.win_rate}%</p>
            <p><strong>Average Trophy Change:</strong> ${data.avg_trophy_change}</p>
            <p>${data.message}</p>
        `;

        // Show card usage
        const sortedCards = Object.entries(data.card_percentages).sort((a,b) => b[1]-a[1]);
        sortedCards.forEach(([name, pct]) => {
            const cardDiv = document.createElement("div");
            cardDiv.className = "card";
            cardDiv.innerHTML = `<span class="card-name">${name}</span><span>${pct.toFixed(2)}%</span>`;
            cardsContainer.appendChild(cardDiv);
        });

    } catch (err) {
        console.error(err);
        alert("Failed to fetch player data. Make sure FastAPI backend is running.");
    }
}
