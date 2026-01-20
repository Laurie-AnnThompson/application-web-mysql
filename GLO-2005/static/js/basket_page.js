/**
 * Description :
 * -----------
 * Ce script gère l'affichage et la mise à jour du panier (livres dans la commande) sur la page.
 * Il effectue les opérations suivantes :
 *  - Affichage des livres du panier depuis le serveur ou le stockage local.
 *  - Mise à jour du récapitulatif de la commande (sous-total, taxe, frais de port, etc.).
 *  - Modification des quantités et suppression des livres du panier via des appels à l'API.
 *  - Redirection vers la page de paiement lorsque l'utilisateur continue.
 *
 * Les fonctions principales sont :
 *    - displayBooksInBasket() : Affiche les livres présents dans le panier.
 *    - updateOrderSummary()   : Calcule et affiche le résumé de la commande.
 *    - modifierQuantite(isbn, nouvelleQuantite) : Modifie la quantité d'un livre sélectionné.
 *    - deleteBook(isbn, commande_idParam) : Supprime un livre du panier.
 *    - addFunctionToOrderBtn() : Ajoute le comportement de redirection du bouton de paiement.
 */

const jsonHeaders = { "Content-Type": "application/json" };

// Exécution des fonctions principales dès que le DOM est chargé.
document.addEventListener("DOMContentLoaded", function () {
  displayBooksInBasket();
  updateOrderSummary();
  addFunctionToOrderBtn();
});

/**
 * Affiche les livres du panier.
 * Récupère les données du panier soit depuis l'API si une commande existe, soit depuis le stockage local.
 */
async function displayBooksInBasket() {
  const booksContainer = document.getElementById("books-container");
  if (!booksContainer) {
    console.error("books-container introuvable !");
    return;
  }

  // Vider le conteneur avant de réafficher
  booksContainer.innerHTML = "";
  const commande_id = sessionStorage.getItem("commande_id");

  if (commande_id) {
    try {
      const response = await fetch(`/get_books_in_basket?commande_id=${commande_id}`);
      const data = await response.json();
      console.log("Données du panier (serveur) :", data);
      if (!data.books || data.books.length === 0) {
        booksContainer.innerHTML = "<p>No books in basket</p>";
        return;
      }
      data.books.forEach(book => {
        const bookContainer = document.createElement("div");
        bookContainer.classList.add("book-container");

        // Affichage du titre
        const titleDiv = document.createElement("div");
        titleDiv.classList.add("book-title");
        titleDiv.textContent = book.titre;
        bookContainer.appendChild(titleDiv);

        // Affichage du prix
        const priceDiv = document.createElement("div");
        priceDiv.classList.add("price-div");
        priceDiv.textContent = "$" + parseFloat(book.prix).toFixed(2);
        bookContainer.appendChild(priceDiv);

        // Zone de modification de la quantité
        const inputField = document.createElement("div");
        inputField.classList.add("input-field");
        const label = document.createElement("label");
        label.htmlFor = "quantite-" + book.isbn;
        label.textContent = "Quantity";
        inputField.appendChild(label);

        const input = document.createElement("input");
        input.type = "number";
        input.id = "quantite-" + book.isbn;
        input.name = "quantity";
        input.min = "1";
        input.value = book.quantite;
        input.addEventListener("change", function () {
          modifierQuantite(book.isbn, this.value);
        });
        inputField.appendChild(input);
        bookContainer.appendChild(inputField);

        // Affichage de la couverture du livre
        const coverImg = document.createElement("img");
        coverImg.classList.add("nocover-icon");
        coverImg.alt = book.titre;
        coverImg.src = book.couverture || "https://placehold.co/100x150?text=No+Cover";
        bookContainer.appendChild(coverImg);

        // Bouton de suppression du livre
        const deleteDiv = document.createElement("div");
        deleteDiv.classList.add("delete-book");
        const deleteImg = document.createElement("img");
        deleteImg.src = "../datas/trash-can.png";
        deleteImg.alt = "Supprimer";
        deleteImg.classList.add("delete-icon");
        deleteImg.addEventListener("click", () => {
          window.deleteBook(book.isbn, commande_id);
        });
        deleteDiv.appendChild(deleteImg);
        bookContainer.appendChild(deleteDiv);

        booksContainer.appendChild(bookContainer);
      });
    } catch (error) {
      console.error("Erreur lors du chargement des livres :", error);
    }
  } else {
    // Utiliser le panier local (localStorage) s'il n'y a pas de commande côté serveur
    let localCart = JSON.parse(localStorage.getItem("localCart")) || [];
    if (localCart.length === 0) {
      booksContainer.innerHTML = "<p>No books in basket</p>";
      return;
    }
    localCart.forEach(item => {
      const bookContainer = document.createElement("div");
      bookContainer.classList.add("book-container");

      const titleDiv = document.createElement("div");
      titleDiv.classList.add("book-title");
      titleDiv.textContent = item.titre;
      bookContainer.appendChild(titleDiv);

      const priceDiv = document.createElement("div");
      priceDiv.classList.add("price-div");
      priceDiv.textContent = "$" + parseFloat(item.prix).toFixed(2);
      bookContainer.appendChild(priceDiv);

      const inputField = document.createElement("div");
      inputField.classList.add("input-field");
      const label = document.createElement("label");
      label.htmlFor = "quantite-" + item.isbn;
      label.textContent = "Quantité";
      inputField.appendChild(label);

      const input = document.createElement("input");
      input.type = "number";
      input.id = "quantite-" + item.isbn;
      input.name = "quantity";
      input.min = "1";
      input.value = item.quantity;
      input.addEventListener("change", function () {
        modifierQuantite(item.isbn, this.value);
      });
      inputField.appendChild(input);
      bookContainer.appendChild(inputField);

      const coverImg = document.createElement("img");
      coverImg.classList.add("nocover-icon");
      coverImg.alt = item.titre;
      coverImg.src = item.couverture || "https://placehold.co/100x150?text=No+Cover";
      bookContainer.appendChild(coverImg);

      const deleteDiv = document.createElement("div");
      deleteDiv.classList.add("delete-book");
      const deleteImg = document.createElement("img");
      deleteImg.src = "../datas/trash-can.png";
      deleteImg.alt = "Supprimer";
      deleteImg.classList.add("delete-icon");
      deleteImg.addEventListener("click", () => {
        window.deleteBook(item.isbn);
      });
      deleteDiv.appendChild(deleteImg);
      bookContainer.appendChild(deleteDiv);

      booksContainer.appendChild(bookContainer);
    });
  }
}

/**
 * Calcule et met à jour le résumé de la commande.
 * Récupère les livres dans le panier (serveur ou local), calcule le sous-total,
 * le coût de la livraison, la taxe et met à jour les éléments du DOM affichant le résumé.
 */
async function updateOrderSummary() {
  const commande_id = sessionStorage.getItem("commande_id");
  let subtotal = 0;
  let totalItems = 0;

  if (commande_id) {
    try {
      const response = await fetch(`/get_books_in_basket?commande_id=${commande_id}`);
      const data = await response.json();
      if (data.books && data.books.length > 0) {
        data.books.forEach(item => {
          subtotal += item.prix * item.quantite;
          totalItems += item.quantite;
        });
      }
    } catch (error) {
      console.error("Erreur lors de la mise à jour du résumé :", error);
    }
  } else {
    let localCart = JSON.parse(localStorage.getItem("localCart")) || [];
    localCart.forEach(item => {
      subtotal += item.prix * item.quantity;
      totalItems += item.quantity;
    });
  }

  const taxRate = 0.05;
  const shippingCost = 3.99;
  const tax = subtotal * taxRate;
  const total = subtotal + tax + shippingCost;

  document.querySelector("#subtotal .price").textContent = `$${subtotal.toFixed(2)}`;
  document.querySelector("#shipping .price").textContent = `$${shippingCost.toFixed(2)}`;
  document.querySelector("#tax .price").textContent = `$${tax.toFixed(2)}`;
  document.querySelector("#total-price .total-price").textContent = `$${total.toFixed(2)}`;

  let itemsElement = document.querySelector(".items");
  if (itemsElement) {
    itemsElement.textContent = `${totalItems} items`;
  }
}

/**
 * Modifie la quantité d'un livre dans le panier.
 * @param {number|string} isbn - L'ISBN du livre à modifier.
 * @param {number|string} nouvelleQuantite - La nouvelle quantité.
 */
async function modifierQuantite(isbn, nouvelleQuantite) {
  nouvelleQuantite = parseInt(nouvelleQuantite);
  const commande_id = sessionStorage.getItem("commande_id");

  if (commande_id) {
    try {
      const response = await fetch("/update_quantity", {
        method: "POST",
        headers: jsonHeaders,
        body: JSON.stringify({
          commande_id: commande_id,
          isbn: isbn,
          quantite: nouvelleQuantite
        })
      });
      if (!response.ok) {
        const errorData = await response.json();
        alert("Erreur lors de la mise à jour de la quantité: " + errorData.error);
        displayBooksInBasket();
        updateOrderSummary();
        return;
      }
      const data = await response.json();
      if (data.success) {
        updateOrderSummary();
        displayBooksInBasket();
      } else {
        alert("Échec de la mise à jour de la quantité.");
        displayBooksInBasket();
      }
    } catch (error) {
      console.error("Erreur lors de la mise à jour de la quantité :", error);
      alert("Erreur lors de la mise à jour de la quantité.");
    }
  } else {
    let localCart = JSON.parse(localStorage.getItem("localCart")) || [];
    const index = localCart.findIndex(item => item.isbn === isbn);
    if (index >= 0) {
      localCart[index].quantity = nouvelleQuantite;
      localStorage.setItem("localCart", JSON.stringify(localCart));
      updateOrderSummary();
      displayBooksInBasket();
    }
  }
}

/**
 * Supprime un livre du panier.
 * Si une commande côté serveur existe, envoie une requête à l'API, sinon met à jour le panier local.
 * @param {number|string} isbn - L'ISBN du livre à supprimer.
 * @param {string} [commande_idParam] - L'ID de commande à utiliser.
 */
window.deleteBook = async function deleteBook(isbn, commande_idParam) {
  const commande_id = commande_idParam || sessionStorage.getItem("commande_id");

  if (commande_id) {
    try {
      const response = await fetch(`/delete_book_from_order/${isbn}/${commande_id}`, {
        method: "DELETE",
        headers: jsonHeaders,
      });
      const data = await response.json();
      if (!data.success) {
        console.error("Échec de la suppression du livre :", data.message);
      }
    } catch (error) {
      console.error("Erreur lors de la suppression du livre :", error);
    }
  } else {
    let localCart = JSON.parse(localStorage.getItem("localCart")) || [];
    localCart = localCart.filter(item => item.isbn !== isbn);
    localStorage.setItem("localCart", JSON.stringify(localCart));
  }
  displayBooksInBasket();
  updateOrderSummary();
};

/**
 * Ajoute un gestionnaire d'événement au bouton de commande pour rediriger vers la page de paiement.
 * Si la panier a aucun article, alors nous restons sur la page du panier
 */
function addFunctionToOrderBtn() {
  const btn = document.getElementById("continue-to-payment");
  if (!btn) return;

  btn.addEventListener("click", async (e) => {
    e.preventDefault();
    const commande_id = sessionStorage.getItem("commande_id");
    let hasBooks = false;

    if (commande_id) {
      try {
        const response = await fetch(`/get_books_in_basket?commande_id=${commande_id}`);
        const data = await response.json();
        hasBooks = data.books && data.books.length > 0;
      } catch (error) {
        console.error("Erreur lors de la vérification du panier :", error);
      }
    } else {
      const localCart = JSON.parse(localStorage.getItem("localCart")) || [];
      hasBooks = localCart.length > 0;
    }

    if (!hasBooks) {
      alert("Your basket is empty. Please add at least one book before continuing.");
      return;
    }

    window.location.href = "/checkout";
  });
}
