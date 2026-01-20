DELIMITER $$
CREATE TRIGGER trg_check_stock_before_insert
BEFORE INSERT ON Contient
FOR EACH ROW
BEGIN
    DECLARE available INT;
    DECLARE err_msg CHAR(80);
    -- Récupération du stock disponible pour le livre à insérer
    SELECT stock INTO available FROM inventaires WHERE isbn = NEW.isbn;
    -- Vérification si la quantité demandée dépasse le stock disponible
    IF NEW.quantite > available THEN
        SET err_msg = CONCAT('Stock insuffisant pour ISBN ', NEW.isbn, ' : seulement ', available, ' disponibles.');
        SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT = err_msg;
    END IF;
END$$
DELIMITER ;

DELIMITER $$
CREATE TRIGGER trg_check_stock_before_update
BEFORE UPDATE ON Contient
FOR EACH ROW
BEGIN
    DECLARE available INT;
    DECLARE err_msg CHAR(80);
    -- Récupération du stock disponible pour le livre à mettre à jour
    SELECT stock INTO available FROM inventaires WHERE isbn = NEW.isbn;
    -- Vérification si la nouvelle quantité demandée dépasse le stock disponible
    IF NEW.quantite > available THEN
        SET err_msg = CONCAT('Stock insuffisant pour ISBN ', NEW.isbn, ' : seulement ', available, ' disponibles.');
        SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT = err_msg;
    END IF;
END$$
DELIMITER ;