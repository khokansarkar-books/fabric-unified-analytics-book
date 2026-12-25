CREATE SCHEMA fin;
GO

CREATE TABLE fin.dim_store AS
SELECT store_id, store_name, region
FROM hl_silver.dbo.stores;

CREATE TABLE fin.dim_date AS
SELECT DISTINCT sale_date AS date_key,
       YEAR(sale_date)            AS year_num,
       MONTH(sale_date)           AS month_num,
       DATENAME(weekday, sale_date) AS weekday_name
FROM hl_silver.sales.transactions;
