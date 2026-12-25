CREATE TABLE sales.transactions_clustered
CLUSTER BY (store_id, sale_date)
AS SELECT * FROM sales.transactions;
