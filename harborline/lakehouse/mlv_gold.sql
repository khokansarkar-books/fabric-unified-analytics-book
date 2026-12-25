-- Materialized lake views for hl_gold
-- Runs in: Spark SQL cells in a notebook attached to hl_gold, with env_etl
-- Built in: Lab 8 of "Mastering Microsoft Fabric and Fabric IQ"
-- Needs Tables shortcuts in hl_gold: dbo.transactions and dbo.stores (Lab 8 step 3).

CREATE SCHEMA IF NOT EXISTS mlv;

CREATE MATERIALIZED LAKE VIEW IF NOT EXISTS mlv.clean_transactions
(CONSTRAINT positive_amount CHECK (net_amount > 0) ON MISMATCH DROP)
AS
SELECT txn_id, store_id, product_id, quantity, net_amount, sale_date
FROM dbo.transactions;

CREATE MATERIALIZED LAKE VIEW IF NOT EXISTS mlv.daily_store_sales
AS
SELECT store_id, sale_date, SUM(net_amount) AS net_sales, COUNT(*) AS txn_count
FROM mlv.clean_transactions
GROUP BY store_id, sale_date;

CREATE MATERIALIZED LAKE VIEW IF NOT EXISTS mlv.weekly_region_sales
AS
SELECT s.region, date_trunc('week', d.sale_date) AS week_start,
       SUM(d.net_sales) AS net_sales
FROM mlv.daily_store_sales AS d
JOIN dbo.stores AS s ON s.store_id = d.store_id
GROUP BY s.region, date_trunc('week', d.sale_date);
