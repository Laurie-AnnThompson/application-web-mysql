/**
 * Description :
 * -----------
 * Ce script gère le processus de validation de la commande sur la page de paiement.
 * Il effectue les opérations suivantes :
 *  - Vérifie si une commande existe (via "commande_id" dans sessionStorage), sinon redirige vers le panier.
 *  - Configure le comportement du bouton "Annuler" qui redirige l'utilisateur vers la page du panier.
 *  - Met à jour le résumé de la commande dès le chargement de la page.
 *  - Gère le transfert des articles du panier local vers la commande serveur.
 *  - Récupère et vérifie les informations du formulaire de paiement (nom, email, adresse, etc.).
 *  - Finalise la commande en envoyant les données au serveur via des requêtes fetch.
 *
 * Fonctions principales :
 *    - updateVente()       : Met à jour les ventes (pour la commande) via une requête GET.
 *    - updateOrderSummary(): Récupère les articles dans le panier et met à jour le récapitulatif de la commande.
 *
 */
document.addEventListener("DOMContentLoaded", () => {

  // Récupère l'identifiant de commande depuis la session
  const commande_id = sessionStorage.getItem("commande_id");
  if (!commande_id) {
    // Si aucun panier n'existe, notifier l'utilisateur et rediriger vers la page du panier
    alert("You need at least one book in your basket to checkout.");
    window.location.href = "/basket";
    return;
  }

  // Configuration du bouton "Annuler" pour rediriger l'utilisateur vers le panier en cas d'annulation
  const cancelBtn = document.getElementById("cancel-btn");
  if (cancelBtn) {
    cancelBtn.addEventListener("click", () => {
      window.location.href = "/basket";
    });
  }

  // Met à jour le récapitulatif de la commande dès le chargement de la page
  updateOrderSummary();

  // Ajoute un gestionnaire d'événement au bouton de validation de commande qui déclenche l'update des ventes
  document.getElementById("place-order-btn").addEventListener("click", updateVente);

  /**
   * updateVente :
   * --------------
   * Fonction qui envoie une requête GET pour mettre à jour les ventes associées à la commande.
   * La réponse du serveur est affichée dans la console pour vérification.
   */
  function updateVente() {
    // Récupère l'identifiant de commande depuis la session
    const commande_id = sessionStorage.getItem('commande_id');
    // Construit l'URL de la requête en incluant l'identifiant de la commande
    let getURL = "/update_ventes?commande_id=" + commande_id;
    // Envoie la requête GET
    fetch(getURL)
      .then(response => response.json())
      .then(data => {
        let message = data.success;
        console.log(message);
      });
  }

  // Gestionnaire d'événement pour le bouton "place-order-btn"
  document.getElementById("place-order-btn").addEventListener("click", async () => {
    // Récupération et nettoyage (trim) des informations du formulaire de paiement
    const firstName = document.getElementById("firstName").value.trim();
    const lastName = document.getElementById("lastName").value.trim();
    const email = document.getElementById("email").value.trim();
    const phone = document.getElementById("phone").value.trim();
    const street = document.getElementById("street").value.trim();
    const apt = document.getElementById("apt").value.trim();
    const state = document.getElementById("state").value.trim();
    const zip = document.getElementById("zip").value.trim();
    const comment = document.getElementById("comment").value.trim();

    // Vérification des champs obligatoires et construction d'une liste des champs manquants
    const missingFields = [];
    if (!firstName) missingFields.push("First Name");
    if (!lastName) missingFields.push("Last Name");
    if (!email) missingFields.push("Email");
    if (!street) missingFields.push("Street Address");
    if (!state) missingFields.push("State");
    if (!zip) missingFields.push("Zip Code");
    if (!phone) {
      missingFields.push("Phone Number");
    } else {
      // Vérification du format du numéro de téléphone à l'aide d'une expression régulière
      const phonePattern = /^(?:\d{10}|\(\d{3}\)\d{3}-\d{4}|\d{3}-\d{3}-\d{4})$/;
      if (!phonePattern.test(phone)) {
        alert("Please enter a valid phone number (7–15 digits, numbers/spaces/dashes).");
        return;
      }
    }
    // Si des champs obligatoires sont manquants, alerter l'utilisateur et interrompre le processus
    if (missingFields.length > 0) {
      alert("Please complete the following required fields:\n- " + missingFields.join("\n- "));
      return;
    }

    try {
      // Vérifie à nouveau si un "commande_id" existe dans la session
      let commande_id = sessionStorage.getItem("commande_id");
      if (!commande_id) {
        // Si aucune commande n'existe, créer le client et la commande côté serveur
        const createResponse = await fetch("/create_client_and_order", {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify({
            nom: `${firstName} ${lastName}`,
            email: email
          })
        });
        const createData = await createResponse.json();
        if (!createData.success) {
          // En cas d'erreur lors de la création, afficher un message d'erreur et interrompre le processus
          alert("Error creating client & order: " + createData.message);
          return;
        }
        // Mise à jour du "commande_id" dans la session
        commande_id = createData.commande_id;
        sessionStorage.setItem("commande_id", commande_id);
      }
      console.log("Commande ID utilisée:", commande_id);

      // Transfert du panier local (localCart) vers le panier côté serveur
      let localCart = JSON.parse(localStorage.getItem("localCart")) || [];
      console.log("localCart avant transfert:", localCart);
      if (localCart.length > 0) {
        // Pour chaque élément du panier local, envoyer une requête pour l'ajouter à la commande serveur
        for (let item of localCart) {
          const cartItemData = {
            commande_id: commande_id,
            isbn: item.isbn,
            quantity: item.quantity
          };
          const addResponse = await fetch("/add_to_cart", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify(cartItemData)
          });
          const addData = await addResponse.json();
          console.log(`Réponse add_to_cart pour ISBN ${item.isbn}:`, addData);
          if (!addData.success) {
            // Si l'ajout d'un article échoue, avertir l'utilisateur et interrompre le processus
            alert("Error adding an item to cart: " + addData.message);
            return;
          }
        }
        // Après le transfert, mettre à jour le résumé de la commande
        await updateOrderSummary();
      } else {
        console.log("localCart est vide, aucun transfert nécessaire.");
      }

      // Constitution de l'adresse complète en combinant rue, appartement (si présent), état et code postal
      const address = `${street}${apt ? ", Apt " + apt : ""}, ${state} ${zip}`;

      // Finalisation de la commande en envoyant toutes les informations requises au serveur
      const finalizeResponse = await fetch("/finalize_order", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          commande_id: commande_id,
          email: email,
          nom: `${firstName} ${lastName}`,
          address: address,
          phone: phone,
          comment: comment
        })
      });
      const finalizeData = await finalizeResponse.json();
      if (!finalizeData.success) {
        // Si la finalisation échoue, avertir l'utilisateur avec le message d'erreur retourné
        alert("Error finalizing order: " + finalizeData.message);
        return;
      }
      console.log("Commande finalisée avec succès:", finalizeData);

      // Après une finalisation réussie, vider le panier local et rediriger vers la page de confirmation d'achat
      localStorage.removeItem("localCart");
      window.location.href = `/purchase_confirmation?commande_id=${commande_id}`;
    } catch (error) {
      // Gestion des erreurs en cas de problème pendant le processus de commande
      console.error("Order submission error:", error);
      alert("Something went wrong. Try again later.");
    }
  });
});

/**
 * updateOrderSummary :
 * --------------------
 * Fonction asynchrone qui récupère le résumé de la commande depuis le serveur en fonction de "commande_id".
 * Elle calcule le sous-total, le nombre total d'articles, les frais de port, la taxe et le total final,
 * puis met à jour les éléments correspondants dans le DOM.
 */
async function updateOrderSummary() {
  const commande_id = sessionStorage.getItem("commande_id");
  if (!commande_id) {
    console.log("Aucun commande_id présent, récapitulatif vide.");
    return;
  }
  try {
    // Envoie une requête pour obtenir les livres dans le panier de la commande
    const response = await fetch(`/get_books_in_basket?commande_id=${commande_id}`);
    const data = await response.json();
    console.log("Données reçues pour le résumé:", data);
    let subtotal = 0;
    let totalItems = 0;
    // Parcourt chaque livre pour calculer le sous-total et le nombre total d'articles
    if (data.books && data.books.length > 0) {
      data.books.forEach(book => {
        subtotal += book.prix * book.quantite;
        totalItems += book.quantite;
      });
    }
    // Mise à jour des éléments du DOM avec le récapitulatif de la commande
    document.getElementById("item-count").textContent = totalItems;
    document.getElementById("items-total").textContent = subtotal.toFixed(2);
    document.getElementById("shipping").textContent = "3.99";
    document.getElementById("tax").textContent = (subtotal * 0.05).toFixed(2);
    const orderTotal = subtotal + 3.99 + (subtotal * 0.05);
    document.getElementById("order-total").textContent = orderTotal.toFixed(2);
  } catch (error) {
    // Affiche une erreur dans la console si le récapitulatif ne peut être mis à jour
    console.error("Erreur lors de la mise à jour du récapitulatif:", error);
  }
}
