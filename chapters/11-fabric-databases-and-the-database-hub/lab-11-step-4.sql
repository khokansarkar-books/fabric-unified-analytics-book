BEGIN TRANSACTION;
UPDATE dbo.orders SET status = 'collected' WHERE order_id BETWEEN 1 AND 10;
COMMIT;
