%%sql
CREATE SCHEMA IF NOT EXISTS mlv;

CREATE MATERIALIZED LAKE VIEW IF NOT EXISTS mlv.clean_transactions
(CONSTRAINT positive_amount CHECK (net_amount > 0) ON MISMATCH DROP)
AS
SELECT txn_id, store_id, product_id, quantity, net_amount, sale_date
FROM dbo.transactions;
