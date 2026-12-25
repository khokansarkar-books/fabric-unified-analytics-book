CREATE TABLE fin.fact_sales_frozen AS CLONE OF fin.fact_sales;
DELETE FROM fin.fact_sales WHERE store_id = 1;
SELECT (SELECT COUNT(*) FROM fin.fact_sales)        AS current_rows,
       (SELECT COUNT(*) FROM fin.fact_sales_frozen) AS frozen_rows;
