"""
Fichier récupéré de l'atelier de migration de données du cours de modèles
et langages des bases de données pour l'ingénierie
"""

from database import Database
import os

database = Database()

def parse_sql(filename):
    """
    Lit un fichier .sql et retourne chaque instruction dans une liste de chaînes de caractères

    :param filename: le fichier .sql
    :return: liste d'instructions
    """

    current_dir = os.path.dirname(__file__)
    abs_file_path = os.path.join(current_dir, filename)

    data = open(abs_file_path, 'r').readlines()
    stmts = []
    DELIMITER = ';'
    stmt = ''

    for lineno, line in enumerate(data):
        if not line.strip():
            continue

        if line.startswith('--'):
            continue

        if 'DELIMITER' in line:
            DELIMITER = line.split()[1]
            continue

        if DELIMITER not in line:
            stmt += line.replace(DELIMITER, ';')
            continue

        if stmt:
            stmt += line
            stmts.append(stmt.strip())
            stmt = ''
        else:
            stmts.append(line.strip())
    return stmts


def run_sql_file(cursor, filename, accept_empty=True):
    """
    Exécute chaque instruction d'un fichier .sql

    :param cursor: un curseur pymysql.cursor ouvert
    :param filename: le fichier .sql à exécuter
    :param accept_empty: si vrai, lance une exception si le fichier est vide
    """
    sql_statements = parse_sql(filename)

    if len(sql_statements) == 0 and not accept_empty:
        raise IOError(f"File '{filename}' is empty.")

    for statement in sql_statements:
        cursor.execute(statement)




if __name__ == "__main__":
    # Exécuter les scripts SQL pour créer les tables de la base de données
    run_sql_file(database.cursor, "db_scripts/create_tables.sql")
    with open("datas/authors.txt", "r", encoding="utf-8") as f:
        for line in f:
            fields= [x.strip() for x in line.split(",")]
            auteur_id, nom = fields

            sql = """INSERT INTO auteurs VALUES (%s, %s)"""
            database.cursor.execute(sql, (auteur_id, nom))

    with open("datas/books.txt", "r", encoding="utf-8") as f:
        for line in f:
            fields = [x.strip() for x in line.split(",")]
            isbn, titre, auteur, maison, prix, annee, genre, couverture = fields

            sql = """
            INSERT INTO livres
            (isbn, titre, auteur_id, maison_edition, prix, annee_publication, genre, couverture)
            VALUES
            (%s, %s, %s, %s, %s, %s, %s, %s)
            """

            database.cursor.execute(sql, (isbn, titre, auteur, maison, prix, annee, genre, couverture))

    with open("datas/vente_passe.txt", "r", encoding="utf-8") as f:
        for line in f:
            fields = [x.strip() for x in line.split(",")]
            isbn, quantite = fields
            sql = """INSERT INTO Ventes VALUES (%s, %s)"""

            database.cursor.execute(sql, (isbn, quantite))

    with open("datas/book_stock.txt", "r", encoding="utf-8") as f:
        for line in f:
            fields = [x.strip() for x in line.split(",")]
            isbn, stock = fields
            sql = """INSERT INTO Inventaires VALUES (%s, %s)"""

            database.cursor.execute(sql, (isbn, stock))