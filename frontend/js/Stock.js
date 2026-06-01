async function loadStock() {
    const token = localStorage.getItem("token");

    if (!token) {
        window.location.href = "Login.html";
        return;
    }

    const response = await fetch("http://127.0.0.1:8000/stock", {
        headers: { Authorization: "Bearer " + token }
    });

    const data = await res.json();

    let html = `
        <h2>Stock Overview</h2>
        <table>
            <tr>
                <th>Code</th>
                <th>Name</th>
                <th>Stock</th>
            </tr>
        `;

    data.forEach(item => {
        html += `
            <tr>
                <td>${item.code}</td>
                <td>${item.name}</td>
                <td>${item.stock}</td>
            </tr>
        `;
    });

    html += "</table>";
    content.innerHTML = html;
}