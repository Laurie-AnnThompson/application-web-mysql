/**
 * Description :
 * -----------
 * Ce script gère l'affichage des best-sellers.
 * Il effectue les opérations suivantes :
 *  - Ajoute des écouteurs d'événement sur deux éléments pour afficher les best-sellers.
 *  - La fonction displayBestsellers réinitialise le paramètre "resultSearch" dans le sessionStorage.
 *
 * Fonctions principales :
 *    - displayBestsellers() : Réinitialise "resultSearch" en le mettant à null.
 *
 */

document.addEventListener("DOMContentLoaded", () =>{
    // Récupère l'élément "view-all" et ajoute un gestionnaire de clic pour afficher les best-sellers
    const viewBestseller = document.getElementById('view-all');
    viewBestseller.addEventListener('click', displayBestsellers);
})

document.addEventListener("DOMContentLoaded", () =>{
    // Récupère l'élément "bestsellers" et ajoute un gestionnaire de clic pour afficher les best-sellers
    const bestseller = document.getElementById('bestsellers');
    bestseller.addEventListener('click', displayBestsellers);
})

/**
 * displayBestsellers :
 * ---------------------
 * Réinitialise la valeur de "resultSearch" dans le sessionStorage.
 */
function displayBestsellers(){
    sessionStorage.setItem('resultSearch', null);
}