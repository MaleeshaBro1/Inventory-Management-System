async function saveItem() {
    const token = localStorage.getItem("token");

    const response = await fetch("http://127.0.0.1:8000/items", {
        method: "POST",
        headers:{
            "Authorization": "Bearer " + token,
            "Content-Type": "application/json"
        },

        body: JSON.stringify({
            item_code: document.getElementById("code").value,
            name: document.getElementById("name").value,
            opening_stock: parseInt(document.getElementById("stock").value)
        })
    });

    const data = await response.json();
    document.getElementById("msg").innerHTML =
        response.ok ? "Item Saved" : data.detail;
}

function showItem() {
    document.getElementById("content").innerHTML = `
    <h2>Add Item</h2>
    <input id="code" placeholder="Item Code">
    <input id="name" placeholder="Item Name">
    <input id="stock" type="number" placeholder="Opening Stock">
    <button onclick="addItem()">Save</button>
    <p id="msg"></p>
    `;
}