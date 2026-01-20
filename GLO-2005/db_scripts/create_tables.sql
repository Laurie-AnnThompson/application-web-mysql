DROP TABLE IF EXISTS Contient;
DROP TABLE IF EXISTS Commandes;
DROP TABLE IF EXISTS Clients;
DROP TABLE IF EXISTS Ventes;
DROP TABLE IF EXISTS Inventaires;
DROP TABLE IF EXISTS Livres;
DROP TABLE IF EXISTS Auteurs;

CREATE TABLE IF NOT EXISTS Clients (
  client_id INT AUTO_INCREMENT PRIMARY KEY,
  nom VARCHAR(30) NOT NULL,
  adresse VARCHAR(50) NOT NULL,
  courriel VARCHAR(50) NOT NULL,
  num_telephone VARCHAR(20) NOT NULL
);

CREATE TABLE IF NOT EXISTS Auteurs (
    auteur_id INT PRIMARY KEY,
    nom VARCHAR(50) NOT NULL
);

CREATE TABLE IF NOT EXISTS Livres (
    isbn INT PRIMARY KEY,
    titre VARCHAR(50) NOT NULL,
    auteur_id INT NOT NULL,
    maison_edition VARCHAR(50) NOT NULL,
    prix DOUBLE NOT NULL,
    annee_publication INT NOT NULL,
    genre VARCHAR(30) NOT NULL,
    couverture VARCHAR(200) NOT NULL,
    FOREIGN KEY(auteur_id) REFERENCES Auteurs(auteur_id) ON DELETE RESTRICT ON UPDATE CASCADE
);


CREATE TABLE IF NOT EXISTS Commandes (
    commande_id INT AUTO_INCREMENT PRIMARY KEY,
    date_livraison DATE NOT NULL,
    client_id INT NOT NULL,
    total DECIMAL(10,2),
    commentaire CHAR(255),
    FOREIGN KEY (client_id) REFERENCES Clients(client_id) ON DELETE RESTRICT
);

CREATE TABLE IF NOT EXISTS Contient (
    quantite int NOT NULL,
    commande_id INT NOT NULL,
    isbn INT NOT NULL,
    PRIMARY KEY (commande_id, isbn),
    FOREIGN KEY (commande_id) REFERENCES Commandes(commande_id) ON UPDATE CASCADE ON DELETE CASCADE,
    FOREIGN KEY (isbn) REFERENCES Livres(isbn) ON DELETE RESTRICT ON UPDATE CASCADE
);

CREATE TABLE IF NOT EXISTS Ventes (
    isbn INT NOT NULL PRIMARY KEY,
    quantite INT NOT NULL,
    FOREIGN KEY (isbn) REFERENCES Livres(isbn) ON UPDATE CASCADE ON DELETE RESTRICT
);
CREATE TABLE IF NOT EXISTS Inventaires (
    isbn INT NOT NULL PRIMARY KEY ,
    stock INT NOT NULL,
    FOREIGN KEY (isbn) REFERENCES Livres(isbn) ON UPDATE CASCADE ON DELETE RESTRICT
);
