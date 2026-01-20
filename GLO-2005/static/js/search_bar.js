/**
 * Description :
 * -----------
 * Ce script gère la recherche de livres et l'affichage des résultats et suggestions.
 * Il effectue les opérations suivantes :
 *  - Met à jour les suggestions de recherche en temps réel lors de la saisie.
 *  - Permet la sélection du type de recherche via un menu.
 *  - Enregistre la recherche et navigue vers les pages des résultats ou d'un livre.
 *
 * Fonctions principales :
 *    - searchResult()            : Lance la recherche et affiche les suggestions.
 *    - displaySuggestionResult() : Affiche une suggestion dans la liste.
 *    - getSearchResult()         : Récupère et affiche les résultats de recherche enregistrés.
 *
 */
let type = 'titre';

document.addEventListener("DOMContentLoaded", () =>{
    // Ajoute un écouteur d'événement sur le champ de recherche pour déclencher searchResult au changement
    const searchInput = document.querySelector('#search-result');
    if(searchInput){
        searchInput.addEventListener('input', searchResult);
    }
})
document.addEventListener("DOMContentLoaded", () =>{
    // Ajoute un écouteur sur l'élément permettant d'afficher le menu de sélection du type de recherche
    const menuSearch = document.querySelector('#menu-search');
    if(menuSearch){
        menuSearch.addEventListener('click', showMenu);
    }
})
document.addEventListener("DOMContentLoaded", () =>{
    // Ajoute un écouteur sur chaque élément de la classe "type" pour définir le type de recherche sélectionné
    const menuSearchElement = document.getElementsByClassName('type')
    for (let element of menuSearchElement){
        element.addEventListener('click', selectType);
    }
})
document.addEventListener("DOMContentLoaded", () =>{
    // Ajoute un écouteur sur l'icône de recherche pour enregistrer la recherche lors du clic
    const searchIcon = document.getElementById('search-icon');
    if (searchIcon){
        searchIcon.addEventListener('mousedown', sendSearch);
    }
})
document.addEventListener("DOMContentLoaded", () =>{
    // Récupère et affiche les résultats de recherche enregistrés dès le chargement
    getSearchResult()
})

/**
 * searchResult :
 * ---------------
 * Lance la recherche en temps réel selon l'input utilisateur, vide les anciennes suggestions
 * et envoie une requête pour obtenir de nouvelles suggestions.
 */
function searchResult(){
    let input;
    let search;
    emptyResult();
    input = document.getElementById('search-result').value;
    if(input !== ""){
        getURL = '/search?query=' + input + '&type=' + type;
        fetch(getURL).then(function(response){
            return response.json();
        }).then(function (data){
            search = data.results;

            for (let result of search) {
                displaySuggestionResult(result);
            }
        })
    }
}

/**
 * displaySuggestionResult :
 * --------------------------
 * Affiche une suggestion de recherche dans la liste.
 *
 * @param {string} result - La suggestion à afficher.
 */
function displaySuggestionResult(result){
    let container = document.getElementById('result');
    let linkToSearch = document.createElement('a');
    linkToSearch.setAttribute('href', "/search_results");
    let suggestion = document.createElement('li');
    suggestion.setAttribute('id', result.toString())
    suggestion.innerHTML = result;
    suggestion.addEventListener('click', setSearchInput);
    linkToSearch.appendChild(suggestion);
    container.appendChild(linkToSearch);
}

/**
 * emptyResult :
 * ---------------
 * Vide le conteneur des suggestions de recherche.
 */
function emptyResult(){
    let container = document.getElementById('result');
    while(container.firstChild){
        container.removeChild(container.lastChild);
    }
}

/**
 * showMenu :
 * ----------
 * Affiche le menu de sélection des types de recherche.
 */
function showMenu(){
    const menu = document.querySelector('.option');
    menu.style.display = "block";
}

/**
 * closeMenu :
 * -----------
 * Masque le menu de sélection des types de recherche.
 */
function closeMenu(){
    const menu = document.querySelector('.option');
    menu.style.display = "none";
}

/**
 * selectType :
 * ------------
 * Définit le type de recherche selon l'élément cliqué, puis ferme le menu.
 *
 * @param {Event} e - L'événement de clic.
 */
function selectType(e){
    type = e.target.id;
    closeMenu();
}

/**
 * setSearchInput :
 * -----------------
 * Enregistre dans le sessionStorage la suggestion sélectionnée et masque les suggestions.
 *
 * @param {Event} e - L'événement de clic sur une suggestion.
 */
function setSearchInput(e){
    sessionStorage.setItem('resultSearch', e.target.id);
    const overflow = document.getElementById('result');
    overflow.style.display = "none";
}

/**
 * sendSearch :
 * -------------
 * Enregistre dans le sessionStorage la valeur du champ de recherche lors du clic sur l'icône.
 */
function sendSearch(){
    let resultSearch = document.getElementById('search-result').value;
    sessionStorage.setItem('resultSearch', resultSearch);
}

/**
 * getSearchResult :
 * ------------------
 * Récupère la recherche enregistrée dans le sessionStorage et effectue une requête
 * vers le serveur pour obtenir les résultats correspondants. Les livres trouvés sont
 * affichés via displaySearchResult.
 */
function getSearchResult(){
    const resultSearch = sessionStorage.getItem('resultSearch');
    let getURL= '/get_search_results?query=' + resultSearch;
        fetch(getURL).then(function(response){
            return response.json();
        }).then(function (data){
            let result = data.books;
            for (let book of result){
                displaySearchResult(book);
            }
        });
}

/**
 * displaySearchResult :
 * ----------------------
 * Affiche l'aperçu d'un livre dans le conteneur des résultats.
 *
 * @param {Object} result - L'objet livre contenant ses informations (ex: isbn, title, author).
 */
function displaySearchResult(result){
    let container = document.getElementById('result-search');
    let book = document.createElement('div');
    let linkToBook = document.createElement('a');
    linkToBook.setAttribute('href', '/book');
    book.setAttribute('id', result.isbn);
    book.setAttribute('class', 'book-preview');
    book.addEventListener('mousedown', navigateToBook);
    book.appendChild(createDisplayBook(result));
    linkToBook.appendChild(book);
    container.appendChild(linkToBook);
}

/**
 * navigateToBook :
 * -----------------
 * Récupère les détails d'un livre en fonction de son ISBN et les enregistre dans le sessionStorage.
 *
 * @param {Event} e - L'événement de clic sur l'aperçu du livre.
 */
function navigateToBook(e){
    let isbnBook = e.currentTarget.id;
    let selectedBook;
    getURL = "/book/?isbn=" + isbnBook;
    fetch(getURL).then(response => response.json()
    )
    .then(data => {
        selectedBook = data.book[0];
        sessionStorage.setItem('selectedBook', JSON.stringify(selectedBook));
    })
}

/**
 * createDisplayBook :
 * --------------------
 * Crée et retourne un élément affichant l'aperçu du livre (image, titre et auteur).
 *
 * @param {Object} data - Les informations du livre.
 * @returns {HTMLElement} Le conteneur de l'aperçu du livre.
 */
function createDisplayBook(data){
    let bookContainer = document.createElement('div');
    let image = document.createElement('img');
    image.setAttribute('src', data.couverture);
    bookContainer.appendChild(image);
    let title = document.createElement('div');
    let auteur = document.createElement('div');
    title.innerHTML = data.title;
    auteur.innerHTML = data.author;
    bookContainer.appendChild(title);
    bookContainer.appendChild(auteur);
    return bookContainer;
}
