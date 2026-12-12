
document.addEventListener("DOMContentLoaded", () => {
    fetch("navigation.html")
        .then(response => response.text())
        .then(html => {
            document.getElementById("navigation").innerHTML = html;
        })
        .catch(error => console.error(error));
});
