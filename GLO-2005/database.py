"""
Description :
-----------
Ce module gère la connexion et les opérations sur la base de données, incluant la récupération de livres,
la gestion des commandes, le transfert d'articles dans le panier, et la mise à jour des stocks et ventes.
Il utilise pymysql pour se connecter à la base, et charge les informations de connexion depuis un fichier .env.

Fonctions principales :
   - Database.__init__()       : Initialise la connexion à la base de données et charge les variables d'environnement.
   - Database.get_book_with_isbn() : Récupère les informations détaillées d'un livre à partir de son ISBN.
   - Database.create_client_and_order() : Crée un client et une commande associée.
   - Database.add_to_cart()    : Ajoute un livre dans le panier (table Contient).
   - Database.finalize_order() : Finalise la commande, met à jour le stock et renvoie les informations nécessaires pour le récapitulatif.
   - D'autres méthodes exécutent des requêtes spécifiques sur la base (migrations, mises à jour, recherches, etc.).
"""

import os
import json
from datetime import date, timedelta
import pymysql
from dotenv import load_dotenv


class Database:
    def __init__(self):
        # Charger les variables d'environnement à partir du fichier .env
        # load_dotenv()
        load_dotenv(dotenv_path=".env", override=True)
        self.host = os.getenv("HOST")
        self.port = int(os.getenv("PORT"))
        self.database = os.getenv("DATABASE")
        self.user = os.getenv("USER")
        self.password = os.getenv("PASSWORD")

        # Ouvre la connexion à la base de données dès l'initialisation
        self._open_connection()

        self.migration_counter = 0

    def _open_connection(self):
        # Établit la connexion à la base avec les paramètres fournis et crée un curseur
        self.connection = pymysql.connect(
            host=self.host,
            port=self.port,
            user=self.user,
            password=self.password,
            database=self.database,
            autocommit=True
        )
        self.cursor = self.connection.cursor()

    def close_connection(self):
        # Ferme le curseur et la connexion à la base
        self.cursor.close()
        self.connection.close()

    def get_book_with_isbn(self, id):
        # Récupère un livre et son auteur à partir de l'ISBN
        request = "SELECT L.*, A.nom FROM Livres L, Auteurs A WHERE L.isbn = (%s) AND A.auteur_id = L.auteur_id;"
        self.cursor.execute(request, (id,))
        result = self.cursor.fetchall()
        books = []
        for row in result:
            books.append({
                'isbn': row[0],
                'titre': row[1],
                'auteur': row[8],
                'maison_edition': row[3],
                'prix': float(row[4]),
                'annee_publication': row[5],
                'genre': row[6],
                'couverture': row[7]
            })
        return books

    def obtain_result(self, query):
        # Exécute la procédure stockée MatchingBooks avec le paramètre fourni
        request= f"CALL MatchingBooks(%s);"
        self.cursor.execute(request, (query,))

    def get_bestsellers(self):
        # Exécute la procédure stockée GetBestsellers
        request = "CALL GetBestsellers();"
        self.cursor.execute(request)

    def obtain_genre_results(self, query):
        # Exécute une requête pour obtenir les genres distincts, éventuellement filtrés par une chaîne de caractères
        request = "SELECT DISTINCT L.genre FROM Livres L"
        if query:
            request += f" WHERE L.genre LIKE '{query}%' "
        request += ';'
        self.cursor.execute(request)
        results = [x[0] for x in self.cursor.fetchall()]
        return results

    def obtain_title_results(self, query):
        # Exécute une requête pour obtenir les titres distincts, éventuellement filtrés par une chaîne de caractères
        request = "SELECT DISTINCT L.titre FROM Livres L"
        if query:
            request += f" WHERE L.titre LIKE '{query}%' "
        request += ';'
        self.cursor.execute(request)
        results = [x[0] for x in self.cursor.fetchall()]
        return results

    def obtain_isbn_results(self, query):
        # Exécute une requête pour obtenir les ISBN, éventuellement filtrés par une chaîne de caractères
        request = "SELECT L.isbn FROM Livres L"
        if query:
            request += f" WHERE L.isbn LIKE '{query}%' "
        request += ';'
        self.cursor.execute(request)
        results = [x[0] for x in self.cursor.fetchall()]
        return results

    def obtain_auteur_results(self, query):
        # Exécute une requête pour obtenir les noms d'auteurs, éventuellement filtrés par une chaîne de caractères
        request = "SELECT A.nom FROM auteurs A"
        if query:
            request += f" WHERE A.nom LIKE '{query}%' "
        request += ';'
        self.cursor.execute(request)
        results = [x[0] for x in self.cursor.fetchall()]
        return results

    def get_books_matching_query(self):
        # Récupère une liste de livres correspondant à un résultat de recherche stocké dans la table Resultat
        request = 'SELECT * FROM Resultat LIMIT 20;'
        self.cursor.execute(request)
        result = self.cursor.fetchall()
        books = []
        for row in result:
            books.append({"isbn": row[0],
                          "title": row[1],
                          "author": row[2],
                          "prix": row[3],
                          "couverture": row[4]})
        return books

    def create_client_and_order(self, email, nom):
        """
        Crée un client et une commande associée.
        Si le client existe déjà, son client_id est récupéré; sinon, un nouveau client est créé.
        La commande est ensuite créée avec une date de livraison fixée à aujourd'hui + 14 jours.
        Retourne un dictionnaire contenant success, client_id et commande_id.
        """
        try:
            query = "SELECT client_id FROM Clients WHERE courriel = %s"
            self.cursor.execute(query, (email,))
            result = self.cursor.fetchone()
            if result:
                client_id = result[0]
            else:
                insert_client = "INSERT INTO Clients (nom, adresse, courriel, num_telephone) VALUES (%s, %s, %s, %s)"
                self.cursor.execute(insert_client, (nom, "", email, 0))
                self.connection.commit()
                client_id = self.cursor.lastrowid

            delivery_date = date.today() + timedelta(days=14)
            query_order = "INSERT INTO Commandes (client_id, date_livraison) VALUES (%s, %s)"
            self.cursor.execute(query_order, (client_id, delivery_date))
            self.connection.commit()
            commande_id = self.cursor.lastrowid

            return {"success": True, "client_id": client_id, "commande_id": commande_id}
        except Exception as e:
            print("Erreur in create_client_and_order_db:", e)
            return {"success": False, "message": str(e)}

    def add_to_cart(self, commande_id, isbn, quantity):
        """
        Ajoute un livre au panier (table Contient) pour une commande donnée.
        Vérifie la disponibilité du stock et effectue une insertion ou une mise à jour en conséquence.
        Retourne un dictionnaire indiquant le succès ou l'échec de l'opération.
        """
        try:
            stock_query = "SELECT stock FROM inventaires WHERE isbn = %s"
            self.cursor.execute(stock_query, (isbn,))
            stock_result = self.cursor.fetchone()
            if stock_result is None:
                return {"success": False, "message": "Livre introuvable"}
            available_stock = stock_result[0]

            check_query = "SELECT quantite FROM Contient WHERE commande_id = %s AND isbn = %s"
            self.cursor.execute(check_query, (commande_id, isbn))
            result = self.cursor.fetchone()
            current_quantity = result[0] if result else 0

            if current_quantity + quantity > available_stock:
                return {"success": False, "message": f"Stock insuffisant : il ne reste que {available_stock - current_quantity} exemplaires disponibles."}

            if result:
                new_quantity = current_quantity + quantity
                update_query = "UPDATE Contient SET quantite = %s WHERE commande_id = %s AND isbn = %s"
                self.cursor.execute(update_query, (new_quantity, commande_id, isbn))
            else:
                insert_query = "INSERT INTO Contient (commande_id, isbn, quantite) VALUES (%s, %s, %s)"
                self.cursor.execute(insert_query, (commande_id, isbn, quantity))

            self.connection.commit()
            return {"success": True}
        except Exception as e:
            print("Erreur MySQL in add_to_cart_in_db:", e)
            return {"success": False, "message": str(e)}

    def update_client_info(self, commande_id, nom, adresse, email, phone):
        """
        Met à jour les informations du client dans la table Clients pour le client associé à la commande.
        Retourne le client_id mis à jour.
        """
        query_client = "SELECT client_id FROM Commandes WHERE commande_id = %s"
        self.cursor.execute(query_client, (commande_id,))
        row = self.cursor.fetchone()
        if not row:
            raise Exception("Commande introuvable")
        client_id = row[0]

        update_client = """
            UPDATE Clients
            SET nom = %s, adresse = %s, courriel = %s, num_telephone = %s
            WHERE client_id = %s
        """
        self.cursor.execute(update_client, (nom, adresse, email, phone, client_id))
        self.connection.commit()
        return client_id

    def finalize_order(self, commande_id, comment=None):
        """
        Finalise la commande en :
          - Récupérant les livres du panier,
          - Calculant le total de la commande (sous-total + frais + taxe),
          - Créant un résumé minimal en JSON,
          - Mise à jour de la commande et du stock.
        Retourne un tuple contenant la liste complète des livres pour l'e-mail, le total de la commande et la date de livraison.
        """
        books = self.get_books_in_basket(commande_id)
        if not books:
            raise Exception("No books found for this order")

        full_book_list = []  # Informations détaillées pour le récapitulatif
        minimal_book_list = []  # Résumé minimal (ISBN et quantité)
        subtotal = 0.0

        for book in books:
            fb = {
                "title": book["titre"],
                "author": book["auteur"],
                "publisher": book["maison_edition"],
                "year": book["annee_publication"],
                "genre": book["genre"],
                "cover": book["couverture"],
                "price": book["prix"],
                "quantity": book["quantite"],
                "isbn": str(book["isbn"])
            }
            full_book_list.append(fb)

            minimal_book_list.append({
                "isbn": str(book["isbn"]),
                "quantite": book["quantite"]
            })

            subtotal += book["prix"] * book["quantite"]

        # Calcul des frais et du total
        shipping = 3.99
        tax = subtotal * 0.05
        order_total = subtotal + shipping + tax

        # Mise à jour de la commande avec le résumé minimal et le total
        update_order = "UPDATE Commandes SET total = %s, commentaire = %s WHERE commande_id = %s"
        self.cursor.execute(update_order, (order_total, comment, commande_id))
        self.connection.commit()

        for book in books:
            update_stock = "UPDATE inventaires SET stock = stock - %s WHERE isbn = %s"
            self.cursor.execute(update_stock, (book["quantite"], book["isbn"]))
        self.connection.commit()

        query_delivery = "SELECT date_livraison FROM Commandes WHERE commande_id = %s"
        self.cursor.execute(query_delivery, (commande_id,))
        delivery_result = self.cursor.fetchone()
        if delivery_result:
            delivery_date = delivery_result[0].strftime("%Y-%m-%d")
        else:
            delivery_date = "N/A"

        return full_book_list, order_total, delivery_date

    def get_books_in_basket(self, commande_id):
        """
        Récupère les livres présents dans le panier pour une commande donnée.
        Retourne une liste de dictionnaires contenant les informations nécessaires.
        """
        try:
            query = """
            SELECT l.*, c.quantite, A.nom, I.stock
            FROM Livres l
            JOIN Contient c ON l.isbn = c.isbn
            JOIN Auteurs A ON l.auteur_id = A.auteur_id
            JOIN Inventaires I ON l.isbn = I.isbn
            WHERE c.commande_id = %s
            """
            self.cursor.execute(query, (commande_id,))
            result = self.cursor.fetchall()
            books = []
            for row in result:
                books.append({
                    'isbn': row[0],
                    'titre': row[1],
                    'auteur': row[9],
                    'maison_edition': row[3],
                    'prix': float(row[4]),
                    'annee_publication': row[5],
                    'genre': row[6],
                    'couverture': row[7],
                    'stock': row[10],
                    'quantite': row[8]
                })
            return books
        except Exception as e:
            print("Erreur MySQL:", str(e))
            return []

    def update_quantity(self, commande_id, isbn, quantite):
        """
        Met à jour la quantité d'un livre dans le panier pour une commande donnée.
        Vérifie le stock disponible et renvoie True si la mise à jour est un succès, sinon False.
        """
        try:
            query_stock = "SELECT stock FROM inventaires WHERE isbn = %s"
            self.cursor.execute(query_stock, (isbn,))
            stock_result = self.cursor.fetchone()
            if stock_result is None:
                raise Exception("Livre introuvable")
            available_stock = stock_result[0]

            if quantite > available_stock:
                raise Exception(f"Stock insuffisant : il ne reste que {available_stock} exemplaires disponibles.")

            query = """
                UPDATE Contient 
                SET quantite = %s 
                WHERE commande_id = %s AND isbn = %s
            """
            self.cursor.execute(query, (quantite, commande_id, isbn))
            self.connection.commit()
            return True
        except Exception as e:
            print("Erreur in update_quantity:", e)
            return False

    def update_ventes(self, commande_id):
        """
        Met à jour les ventes pour une commande donnée en appelant la procédure stockée UpdateVente.
        Retourne True si la mise à jour est un succès, sinon False.
        """
        try:
            query = """CALL UpdateVente(%s);"""
            self.cursor.execute(query, (commande_id,))
            self.connection.commit()
            return True
        except Exception as e:
            print("Erreur in update_ventes:", e)
            return False

    def delete_book_from_order(self, isbn, commande_id):
        """
        Supprime un livre d'une commande donnée en supprimant l'entrée correspondante de la table Contient.
        Retourne True si la suppression est un succès, sinon False.
        """
        try:
            query = """
            DELETE FROM Contient
            WHERE isbn = %s AND commande_id = %s
            """
            self.cursor.execute(query, (isbn, commande_id))
            self.connection.commit()
            return True
        except Exception as e:
            return False


if __name__ == "__main__":
    database = Database()
    database.close_connection()
