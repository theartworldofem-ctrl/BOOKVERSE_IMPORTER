
const scriptURL = document.currentScript.src;

// Automatically determine website root
const siteRoot = new URL("../../", scriptURL);

// Load navigation
document.addEventListener("DOMContentLoaded", async () => {

    const navContainer = document.getElementById("navigation");

    if (!navContainer) {
        console.error("Navigation container not found!");
        return;
    }

    try {
        const response = await fetch(
            new URL("navigation.html", siteRoot)
        );

        if (!response.ok) {
            throw new Error(`Navigation failed: ${response.status}`);
        }

        const html = await response.text();

        navContainer.innerHTML = html;

        // Automatically correct all internal navigation links
        navContainer.querySelectorAll("[data-site-link]").forEach(link => {
            link.href = new URL(
                link.dataset.siteLink,
                siteRoot
            ).href;
        });

        console.log("Navigation loaded successfully!");

    } catch (error) {
        console.error("Navigation error:", error);
    }

});
