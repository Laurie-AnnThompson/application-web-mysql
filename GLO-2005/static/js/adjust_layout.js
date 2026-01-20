/*
 * Ajuste la largeur et la hauteur minimale de l'élément ".home-page"
 * en fonction de la taille de la fenêtre.
 */
function adjustLayout() {
    let screenWidth = window.innerWidth;
    let screenHeight = window.innerHeight;
    let homePage = document.querySelector(".home-page");

    if (screenWidth < 768) {
        homePage.style.width = "100%";
    } else if (screenWidth < 1024) {
        homePage.style.width = "95%";
    } else {
        homePage.style.width = "80%";
    }

    homePage.style.minHeight = screenHeight + "px";
}

window.addEventListener("load", adjustLayout);
window.addEventListener("resize", adjustLayout);