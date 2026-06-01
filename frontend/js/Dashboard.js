if (!localStorage.getItem("token")) {
    window.location.href = "Login.html";
}

document.addEventListener("DOMContentLoaded", () => {
    showStock();
});

function logout() {
    localStorage.removeItem("token");
    window.location.href = "Login.html";
}