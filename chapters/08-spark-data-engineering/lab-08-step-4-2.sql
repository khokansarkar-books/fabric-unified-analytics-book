%%sql
CREATE MATERIALIZED LAKE VIEW IF NOT EXISTS mlv.daily_store_sales
AS
SELECT store_id, sale_date, SUM(net_amount) AS net_sales, COUNT(*) AS txn_count
FROM mlv.clean_transactions
GROUP BY store_id, sale_date;
