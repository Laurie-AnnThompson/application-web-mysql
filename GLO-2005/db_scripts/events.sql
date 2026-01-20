DROP EVENT IF EXISTS cleanup_null_total_orders ;

DELIMITER $$

CREATE EVENT IF NOT EXISTS cleanup_null_total_orders
ON SCHEDULE EVERY 30 MINUTE
DO
BEGIN
    DELETE FROM Commandes WHERE total IS NULL;
END $$

DELIMITER ;