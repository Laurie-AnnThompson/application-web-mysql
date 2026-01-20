/**
 * Description :
 * -----------
 * Ce script affiche une liste de livres stockés dans le localStorage sur la page.
 * Il effectue les opérations suivantes :
 *  - Récupère et parse les résultats stockés dans le localStorage.
 *  - Crée dynamiquement pour chaque livre un conteneur affichant sa couverture et ses détails (titre, auteur, prix).
 *  - Ajoute un gestionnaire d'événement sur chaque couverture pour enregistrer le livre sélectionné et rediriger vers la page de résumé.
 *
 * Fonctions principales :
 *    - Affichage dynamique des livres sur la page.
 *
 */
document.addEventListener("DOMContentLoaded", function() {
    // Récupère les données des résultats depuis le localStorage et parse le dictionnaire
    const resultat = JSON.parse(localStorage.getItem('resultats'));
    const dictionnaire = JSON.parse(resultat.data);
    console.log(dictionnaire);

    // Convertit le dictionnaire en tableau de livres et récupère le conteneur d'affichage
    const livres = Object.values(dictionnaire);
    const conteneur = document.getElementById("conteneur");

    // Pour chaque livre, crée un conteneur avec sa couverture et ses détails, puis l'ajoute au DOM
    livres.forEach(function(livre) {
        const livreDiv = document.createElement("div");
        livreDiv.classList.add("livre-container");

        const detailsDiv = document.createElement("div");
        detailsDiv.classList.add("livre-details");
        detailsDiv.innerHTML = `
            <p><strong>Titre:</strong> ${livre.titre}</p>
            <p><strong>Auteur:</strong> ${livre.auteur}</p>
            <p><strong>Prix:</strong> ${livre.prix}</p>
        `;

        const coverImg = document.createElement("img");
        coverImg.src = livre.couverture;
        coverImg.alt = "Couverture du livre";

        // Sur clic, enregistre le livre sélectionné et redirige vers la page de résumé
        coverImg.addEventListener("click", function() {
            sessionStorage.setItem('selectedBook', JSON.stringify(livre));
            window.location.href = "/book_summary.html";
        });

        livreDiv.appendChild(coverImg);
        livreDiv.appendChild(detailsDiv);
        conteneur.appendChild(livreDiv);
    });
});
