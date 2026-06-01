function showTransactions() {
    document.getElementById("content").innerHTML = `
    <h2>Add Transaction</h2>

    <select id="type">
        <option value="GRN">GRN</option>
        <option value="Invoice">Invoice</option>
        <option value="Return">Return</option>
        <option value="Transfer">Transfer</option>
        <option value="damage>">Damage</option>
    </select>

    <input id="itemId placeholder="Item ID">
    <input id="qty" type="number" placeholder="Quantity">
    <input id="ref" placeholder="Reference">

    <button onclick="saveTx()>Save</button>
    <p id="msg"></p>
    `;
}

async function saveTx() {
    const token = localStorage.getItem("token");

    const res = await fetch("http://127.0.0.1:8000/transactions", {
        method: "POST",
        header: {
            "Authorization" : "Bearer" + token,
            "Content-Type": "application/json"
        },

        body: JSON.stringify({
            item_id: parseInt(itemId.value),
            type: type.value,
            quantity: parseInt(qty,value),
            reference: ref.value
        })
    });

    const data = await res.json();
    document.getElementById("msg").innerHTML =
        res.ok ? "Saved Successfully" : data.detail;
}