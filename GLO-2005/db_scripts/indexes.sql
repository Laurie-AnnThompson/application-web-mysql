-- Table Livres
-- Index sur titre pour accélérer les recherches par titre.
CREATE INDEX idx_livres_titre ON Livres(titre);
-- Index sur genre pour accélérer les filtres par genre.
CREATE INDEX idx_livres_genre ON Livres(genre);

-- Table Auteurs
-- Index sur nom pour optimiser les recherches par nom d'auteur.
CREATE INDEX idx_auteurs_nom ON Auteurs(nom);
