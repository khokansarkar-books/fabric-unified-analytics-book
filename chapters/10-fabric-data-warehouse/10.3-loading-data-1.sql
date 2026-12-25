CREATE TABLE fin.stg_sales AS
SELECT txn_id, store_id, product_id, sale_date, quantity, net_amount
FROM hl_silver.sales.transactions
WHERE sale_date >= DATEADD(day, -30, CAST(GETDATE() AS date));
