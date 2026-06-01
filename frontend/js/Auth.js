async function login() {
    const username = document.getElementById("username").value;
    const password = document.getElementById("password").value;

    const response = await fetch("http://127.0.0.1:8000/auth/login", {
        method: "POST",
        headers: {
            "content-type": "application/x-www-form-urlencoded"
        },
        body: new URLSearchParams({
            username,
            password
        })
    });


    const data = await response.json();

    if (!response.ok) {
        document.getElementById("error").innerText = data.detail;
        return;
}

localStorage.setItem("token", data.access_token);
window.location.href = "Dashboard.html";

}


