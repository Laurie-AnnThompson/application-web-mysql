/**
 * Description :
 * -----------
 * Ce script gère l'affichage des détails d'un livre stocké dans le sessionStorage et permet à l'utilisateur
 * d'ajouter ce livre au panier via un appel à la route "/add_to_cart". Si aucune commande n'existe, il en crée une
 * en appelant "/create_client_and_order" avec des informations par défaut.
 *
 * Les principales étapes sont :
 *    - Récupération et affichage des détails du livre.
 *    - Création d'une commande côté serveur si nécessaire.
 *    - Ajout du livre dans le panier (via l'API) en envoyant l'ISBN et la quantité.
 */

// Définition des headers pour les requêtes JSON
const jsonHeaders = { "Content-Type": "application/json" };

// Lorsque le DOM est entièrement chargé, exécute les fonctions d'affichage et d'initialisation.
document.addEventListener("DOMContentLoaded", function () {
    // Récupère le livre stocké dans la sessionStorage
    const bookDetailsStr = sessionStorage.getItem('selectedBook');
    if (!bookDetailsStr) {
        console.error("No selectedBook found in sessionStorage.");
        return;
    }

    // Parse les détails du livre et gérer les éventuelles erreurs de parsing
    let bookDetails;
    try {
        bookDetails = JSON.parse(bookDetailsStr);
    } catch (e) {
        console.error("Erreur lors du parsing de 'selectedBook':", e);
        return;
    }

    // Affichage des informations du livre dans les éléments HTML correspondants
    const coverImg = document.getElementById("coverImage");
    if (coverImg) {
        coverImg.src = bookDetails.couverture || "fallback-cover.jpg";
    }
    document.getElementById("bookTitle").textContent = bookDetails.titre || "Titre inconnu";
    document.getElementById("bookAuthor").textContent = "Author: " + (bookDetails.auteur || "Inconnu");
    document.getElementById("bookPublisher").textContent = "Publisher: " + (bookDetails.maison_edition || "Inconnu");
    document.getElementById("bookYear").textContent = "Year of publication: " + (bookDetails.annee_publication || "Inconnu");
    document.getElementById("bookGenre").textContent = "Genre: " + (bookDetails.genre || "Inconnu");
    document.getElementById("bookISBN").textContent = "ISBN: " + (bookDetails.isbn || "Inconnu");
    document.getElementById("bookPrice").innerHTML = `<strong>Price: $${bookDetails.prix || "0.00"}</strong>`;

    // Ajout d'un écouteur d'événement sur le bouton d'ajout au panier
    const addToCartBtn = document.getElementById("addToCartBtn");
    addToCartBtn.addEventListener("click", async function () {
        // Récupération de la quantité entrée par l'utilisateur
        const qtyInput = document.getElementById("quantity");
        const quantity = parseInt(qtyInput.value, 10) || 1;

        // Vérifier si une commande côté serveur existe déjà dans le sessionStorage
        let commande_id = sessionStorage.getItem("commande_id");
        if (!commande_id) {
            // Si aucune commande n'existe, on en crée une avec des valeurs par défaut
            const firstName = "Prénom";
            const lastName = "Nom";
            const email = "exemple@domaine.com";

            try {
                const createResponse = await fetch("/create_client_and_order", {
                    method: "POST",
                    headers: { "Content-Type": "application/json" },
                    body: JSON.stringify({ nom: `${firstName} ${lastName}`, email: email })
                });
                const createData = await createResponse.json();
                if (!createData.success) {
                    alert("Erreur lors de la création de commande: " + createData.message);
                    return;
                }
                // Enregistre le commande_id dans le sessionStorage
                commande_id = createData.commande_id;
                sessionStorage.setItem("commande_id", commande_id);
            } catch (error) {
                console.error("Erreur lors de la création de commande:", error);
                alert("Erreur lors de la création de commande.");
                return;
            }
        }

        // Prépare les données à envoyer pour l'ajout au panier
        const cartItemData = {
            commande_id: commande_id,
            isbn: bookDetails.isbn,
            quantity: quantity
        };

        try {
            // Appelle la route /add_to_cart pour ajouter l'article et déclencher les triggers
            const response = await fetch("/add_to_cart", {
                method: "POST",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify(cartItemData)
            });
            const data = await response.json();
            if (data.success) {
                alert("Book added to cart!");
            } else {
                alert("Error: " + data.message);
            }
        } catch (error) {
            console.error("Erreur lors de l'ajout au panier:", error);
            alert("Erreur lors de l'ajout au panier.");
        }
    });
});
