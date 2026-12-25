%%sql
ALTER TABLE sales.transactions ADD CONSTRAINT positive_qty CHECK (quantity > 0);
INSERT INTO sales.transactions (txn_id, store_id, product_id, quantity, unit_price, sale_date, net_amount)
VALUES (-1, 1, 1, 0, 1.00, current_date(), 0.00);
