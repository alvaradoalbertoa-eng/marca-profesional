
const menuButton = document.getElementById("menu-btn");
const menu = document.getElementById("menu");

function closeMenu() {
    menu.classList.remove("active");
    menuButton.setAttribute("aria-expanded", "false");
    menuButton.setAttribute("aria-label", "Abrir menú");
}

menuButton.addEventListener("click", () => {
    const isOpen = menu.classList.toggle("active");

    menuButton.setAttribute("aria-expanded", String(isOpen));
    menuButton.setAttribute(
        "aria-label",
        isOpen ? "Cerrar menú" : "Abrir menú"
    );
});

document.querySelectorAll("#menu a").forEach(link => {
    link.addEventListener("click", closeMenu);
});

document.addEventListener("keydown", event => {
    if (event.key === "Escape") {
        closeMenu();
    }
});

document.getElementById("year").textContent =
    new Date().getFullYear();
