const button = document.getElementById("welcome");
if (button) {
    button.addEventListener("click", function () {
        document.getElementById("message").textContent = "Welcome to Tech Amplifiers!";
    });
}
