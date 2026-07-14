// =====================================
// WiFi Intelligence Dashboard
// Search + Auto Refresh
// =====================================

document.addEventListener("DOMContentLoaded", function () {

    const searchInput = document.getElementById("searchInput");

    // Search Function
    searchInput.addEventListener("keyup", filterTable);

    // Refresh table every 5 seconds
    setInterval(refreshNetworks, 5000);

});


function filterTable() {

    const filter = document
        .getElementById("searchInput")
        .value
        .toLowerCase()
        .trim();

    const rows = document.querySelectorAll("#networkTable tbody tr");

    rows.forEach(function (row) {

        const text = row.textContent.toLowerCase();

        row.style.display = text.includes(filter) ? "" : "none";

    });

}


async function refreshNetworks() {

    try {

        const response = await fetch("/api/networks");
        const networks = await response.json();

        const tbody = document.querySelector("#networkTable tbody");

        tbody.innerHTML = "";

        networks.forEach(function (n) {

            const reasons =
                n.reasons && n.reasons.length
                    ? n.reasons.join(", ")
                    : "None";

            tbody.innerHTML += `
                <tr class="${n.risk_level.toLowerCase()}">
                    <td>${n.ssid}</td>
                    <td>${n.bssid}</td>
                    <td>${n.signal} dBm</td>
                    <td>${n.signal_quality}</td>
                    <td>${n.security}</td>
                    <td>${n.risk_score}/100</td>
                    <td>
                        <span class="badge ${n.risk_level.toLowerCase()}">
                            ${n.risk_level}
                        </span>
                    </td>
                    <td>${reasons}</td>
                </tr>
            `;

        });

        // Apply search filter again after refreshing
        filterTable();

    } catch (error) {

        console.error("Refresh failed:", error);

    }

}