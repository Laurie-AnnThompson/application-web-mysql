-- --------------------------
-- Procédure : GetBestSellers
-- --------------------------
DROP PROCEDURE IF EXISTS GetBestSellers;
DELIMITER //
CREATE PROCEDURE GetBestSellers()
BEGIN
    -- Déclaration de la variable pour stocker l'ISBN du livre courant
    DECLARE isbnLivre INT;
    -- Variable pour contrôler la fin du curseur
    DECLARE lecture_complete int DEFAULT FALSE;
    -- Déclaration du curseur parcourant les ISBN dans la table temporaire Bestsellers
    DECLARE curseur CURSOR FOR SELECT isbn FROM Bestsellers;
    -- Gestionnaire pour terminer la lecture lorsque le curseur ne trouve plus de ligne
    DECLARE CONTINUE HANDLER FOR NOT FOUND SET lecture_complete = TRUE;

    -- Supprime les tables temporaires si elles existent déjà
    DROP TABLE IF EXISTS Resultat;
    DROP TABLE IF EXISTS Bestsellers;
    -- Création de la table temporaire pour stocker les résultats
    CREATE TEMPORARY TABLE IF NOT EXISTS Resultat(
        isbn integer PRIMARY KEY,
        titre VARCHAR(50) NOT NULL,
        auteur VARCHAR(50) NOT NULL,
        prix DOUBLE NOT NULL,
        couverture VARCHAR(200) NOT NULL
    );
    -- Création de la table temporaire pour stocker les ISBN des bestsellers
    CREATE TEMPORARY TABLE IF NOT EXISTS Bestsellers (isbn int);

    -- Insertion des ISBN des livres les mieux vendus dans Bestsellers
    INSERT INTO Bestsellers (SELECT V.isbn FROM ventes V ORDER BY V.quantite DESC LIMIT 20);

    OPEN curseur;
    lecture: LOOP
        FETCH curseur INTO isbnLivre;
        IF lecture_complete THEN
            LEAVE lecture;
        end if ;
        -- Insertion dans Resultat des détails du livre en récupérant les informations de la table livres et auteurs
        INSERT INTO Resultat (SELECT L.isbn, L.titre, A.nom, L.prix, L.couverture
                              FROM livres L, auteurs A WHERE L.isbn = isbnLivre AND A.auteur_id = L.auteur_id);
    END LOOP lecture;
    CLOSE curseur;
end //
DELIMITER ;

-- --------------------------
-- Procédure : MatchingBooks
-- --------------------------
DROP PROCEDURE IF EXISTS MatchingBooks;
DELIMITER //
CREATE PROCEDURE MatchingBooks(IN query varchar(255))
BEGIN
    -- Variables pour stocker les informations de chaque ligne du curseur
    DECLARE t varchar(255);
    DECLARE i integer;
    DECLARE g varchar(255);
    DECLARE a integer;
    DECLARE nom varchar(255);
    DECLARE lecture_complete integer DEFAULT FALSE;
    -- Curseur parcourant tous les livres avec leur titre, ISBN, genre et auteur_id
    DECLARE curseur CURSOR FOR SELECT L.titre, L.isbn, L.genre, L.auteur_id FROM Livres L;
    -- Gestionnaire pour finir la lecture du curseur
    DECLARE CONTINUE HANDLER FOR NOT FOUND SET lecture_complete = TRUE;

    DROP TABLE IF EXISTS Resultat;
    -- Création d'une table temporaire pour stocker les livres correspondant à la recherche
    CREATE TEMPORARY TABLE IF NOT EXISTS Resultat(
        isbn integer PRIMARY KEY,
        titre VARCHAR(50) NOT NULL,
        auteur VARCHAR(50) NOT NULL,
        prix DOUBLE NOT NULL,
        couverture VARCHAR(200) NOT NULL
    );
    OPEN curseur;
    lecture: LOOP
        FETCH curseur INTO t, i, g, a;
        IF lecture_complete THEN
            LEAVE lecture;
        end if;
        SELECT A.nom INTO nom FROM auteurs A WHERE A.auteur_id = a;
        -- Si le titre, l'ISBN, le genre ou le nom de l'auteur commencent par la chaîne query
        IF (t LIKE CONCAT(query, '%') OR CAST(i AS CHAR) LIKE CONCAT(query, '%') OR g LIKE CONCAT(query, '%') OR nom LIKE CONCAT(query, '%')) THEN
            -- Insertion dans Resultat des informations du livre correspondant
            INSERT INTO Resultat SELECT L.isbn,L.titre, A.nom, L.prix, L.couverture FROM Livres L, auteurs A WHERE L.isbn = i AND A.auteur_id = L.auteur_id;
        end if;

    end loop lecture;

end //
DELIMITER ;

-- --------------------------
-- Procédure : UpdateVente
-- --------------------------
DROP PROCEDURE IF EXISTS UpdateVente;
DELIMITER //
CREATE PROCEDURE UpdateVente(IN commande_id INT)
BEGIN
    -- Variables pour stocker l'ISBN et la quantité de chaque livre dans le panier
    DECLARE i INT;
    DECLARE q INT;
    DECLARE lecture_complete INT DEFAULT FALSE;
    -- Curseur parcourant les livres et quantités pour la commande donnée
    DECLARE curseur CURSOR FOR SELECT C.isbn, C.quantite FROM CONTIENT C WHERE C.commande_id = commande_id;
    -- Gestionnaire pour terminer la boucle lorsque toutes les lignes ont été traitées
    DECLARE CONTINUE HANDLER FOR NOT FOUND SET lecture_complete = TRUE;

    OPEN curseur;
    lecture: LOOP
           FETCH curseur INTO i, q;
           IF lecture_complete THEN
              LEAVE lecture;
           END IF;
           -- Mise à jour de la table Ventes pour augmenter la quantité vendue pour chaque ISBN
           UPDATE Ventes V SET V.quantite = (V.quantite + q) WHERE V.isbn = i;
    END LOOP lecture;
END //
DELIMITER ;
