"""
Description :
-----------
Ce script constitue l'application Flask de notre site de vente de livres.
Il effectue les opérations suivantes :
 - Configure l'application et Flask-Mail pour l'envoi d'e-mails.
 - Déclare plusieurs routes pour le rendu des pages HTML (accueil, panier, recherche, livre, checkout, confirmation).
 - Gère les requêtes AJAX pour la recherche, la gestion du panier et la finalisation des commandes.
 - Interagit avec la base de données via la classe Database.
 - Envoie un e-mail de confirmation lors de la finalisation d'une commande.

Fonctions principales :
   - get_db()                   : Fournit une connexion à la base de données via g.
   - teardown_db()              : Ferme la connexion à la base après chaque requête.
   - Routes comme /, /basket, /book, /checkout, etc. : Rendent les pages correspondantes.
   - Routes API (/search/, /add_to_cart, /create_client_and_order, /finalize_order, etc.) :
     Effectuent les opérations côté serveur et renvoient des réponses JSON.

"""

from flask import Flask, render_template, send_from_directory, request, jsonify, g
from flask_mail import Mail, Message
from utils.confirmation_email import sendemail
from database import Database

app = Flask(__name__)
app.secret_key = 'key'
app.config['MAIL_SERVER'] = 'smtp.gmail.com'
app.config['MAIL_PORT'] = 587
app.config['MAIL_USE_TLS'] = True
app.config['MAIL_USERNAME'] = 'richardkhoury.er@gmail.com'
app.config['MAIL_PASSWORD'] = 'wrdk xlyl xcem wbnu'
app.config['MAIL_DEFAULT_SENDER'] = 'richardkhoury.er@gmail.com'

mail = Mail(app)


# Fonction pour obtenir une nouvelle connexion à la BD via l'objet g
def get_db():
    if "db" not in g:
        g.db = Database()
    return g.db


# Ferme la connexion à la BD après chaque requête
@app.teardown_appcontext
def teardown_db(exception):
    db = g.pop("db", None)
    if db is not None:
        db.close_connection()


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/basket")
def basket():
    return render_template("basket_page.html")


@app.route("/search_results")
def search_results():
    return render_template("search_results.html")


@app.route("/book")
def book():
    return render_template("book_page.html")


@app.route("/checkout")
def checkout():
    return render_template("checkout.html")


@app.route("/purchase_confirmation")
def confirmation():
    # Récupère le numéro de commande depuis les paramètres et vide le panier
    commande_id = request.args.get("commande_id")
    db = get_db()
    if commande_id:
        try:
            delete_query = "DELETE FROM Contient WHERE commande_id = %s"
            db.cursor.execute(delete_query, (commande_id,))
            db.connection.commit()
            print(f"Panier vidé pour commande_id: {commande_id}")
        except Exception as e:
            print("Erreur lors du vidage du panier :", e)
    else:
        print("Aucun commande_id fourni pour vider le panier")
    return render_template("purchase_confirmation.html")


@app.route("/search/", methods=["GET"])
def get_search():
    # Route pour obtenir les résultats de recherche en fonction d'un type (genre, titre, isbn, auteur)
    db = get_db()
    search_query = request.args.get("query")
    search_type = request.args.get("type")
    if search_type == "genre":
        result = db.obtain_genre_results(query=search_query)
    elif search_type == "titre":
        result = db.obtain_title_results(query=search_query)
    elif search_type == "isbn":
        result = db.obtain_isbn_results(query=search_query)
    elif search_type == "auteur":
        result = db.obtain_auteur_results(query=search_query)
    else:
        result = []
    return jsonify({"status": 200, "results": result})


@app.route("/book/", methods=["GET"])
def get_book():
    # Route pour obtenir les informations détaillées d'un livre via son ISBN
    db = get_db()
    book_isbn = request.args.get("isbn")
    result = db.get_book_with_isbn(book_isbn)
    return jsonify({'status': 200, 'book': result})


@app.route('/datas/<path:filename>')
def serve_images(filename):
    # Sert les fichiers statiques (images) depuis le dossier datas
    return send_from_directory('datas', filename)


@app.route("/get_search_results/", methods=["GET"])
def get_search_results():
    # Route pour obtenir les livres en fonction d'un résultat de recherche
    db = get_db()
    try:
        search_query = request.args.get("query")
        if search_query == "null":
            db.get_bestsellers()
        else:
            db.obtain_result(query=search_query)
        books = db.get_books_matching_query()
        return jsonify({'status': 200, 'books': books})
    except Exception as e:
        print("Erreur dans get_search_results:", e)
        return jsonify({'status': 500, 'message': str(e)})


@app.route('/get_books_in_basket', methods=['GET'])
def get_books_added_in_basket():
    # Route pour récupérer les livres ajoutés dans le panier d'une commande donnée
    commande_id = request.args.get('commande_id')
    db = get_db()
    if not commande_id:
        return jsonify({"status": 400, "error": "No commande id provided"})
    books = db.get_books_in_basket(commande_id)
    return jsonify({"status": 200, "books": books})


@app.route('/update_quantity', methods=['POST'])
def update_quantity_route():
    # Met à jour la quantité d'un livre dans le panier
    db = get_db()
    data = request.json
    success = db.update_quantity(data['commande_id'], data['isbn'], data['quantite'])
    if not success:
        return jsonify({"status": 400, "error": "Stock insuffisant"}), 400
    return jsonify({"status": 200, "success": success})


@app.route('/update_ventes', methods=['GET'])
def update_ventes():
    # Met à jour les ventes en appelant la procédure stockée correspondante
    db = get_db()
    commande_num = request.args.get("commande_id")
    success = db.update_ventes(commande_num)
    if not success:
        return jsonify({"status": 400, "error": "Erreur lors de la mise à jour des ventes"}), 400
    return jsonify({"status": 200, "success": success})


@app.route('/delete_book_from_order/<isbn>/<commande_id>', methods=['DELETE'])
def delete_book_from_order(isbn, commande_id):
    # Supprime un livre de la commande (panier)
    db = get_db()
    success = db.delete_book_from_order(isbn, commande_id)
    if not success:
        return jsonify({"status": 400, "error": "Bad request"})
    return jsonify({"status": 200, "success": success})


@app.route("/add_to_cart", methods=["POST"])
def add_to_cart():
    # Ajoute un livre au panier
    db = get_db()
    data = request.get_json()
    commande_id = data.get("commande_id")
    isbn = data.get("isbn")
    quantity = data.get("quantity", 1)

    if not commande_id or not isbn:
        return jsonify({"success": False, "message": "commande_id et isbn requis"}), 400

    result = db.add_to_cart(commande_id, isbn, quantity)
    if result.get("success"):
        return jsonify({"success": True}), 200
    else:
        return jsonify({"success": False, "message": result.get("message")}), 500


@app.route("/create_client_and_order", methods=["POST"])
def create_client_and_order():
    # Crée un client et une commande, et retourne les identifiants associés
    db = get_db()
    data = request.get_json()
    email = data.get("email")
    nom = data.get("nom")
    if not email or not nom:
        return jsonify({"success": False, "message": "Email et nom requis"}), 400

    result = db.create_client_and_order(email, nom)
    if result.get("success"):
        return jsonify(result), 200
    else:
        return jsonify(result), 500


@app.route("/finalize_order", methods=["POST"])
def finalize_order():
    # Finalise la commande : met à jour les infos du client, finalise la commande, met à jour le stock,
    # et envoie un e-mail de confirmation.
    db = get_db()
    data = request.get_json()
    nom = data.get("nom")
    email = data.get("email")
    adresse = data.get("address")
    commande_id = data.get("commande_id")
    phone = data.get("phone")
    comment = data.get("comment")

    # Vérifie que tous les champs requis sont présents
    if not all([nom, email, adresse, commande_id, phone]):
        return jsonify({"success": False, "message": "Missing required fields"}), 400

    try:
        db.update_client_info(commande_id, nom, adresse, email, phone)

        # Finaliser la commande en ajoutant le détail et en calculant le total
        book_list, order_total, delivery_date = db.finalize_order(commande_id, comment)

        # Envoyer l'e-mail de confirmation
        status_message, status_code = sendemail(mail, email, book_list, delivery_date)
        if status_code != 200:
            return jsonify({"success": False, "message": status_message}), 500
        return jsonify({"success": True}), 200

    except Exception as e:
        print("Error in finalize_order:", e)
        return jsonify({"success": False, "message": str(e)}), 500


if __name__ == "__main__":
    app.run()
