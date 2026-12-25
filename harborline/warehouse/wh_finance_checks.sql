-- wh_finance checks
-- Runs in: the wh_finance Warehouse query editor
-- Built in: Lab 10 steps 5 to 7 of "Mastering Microsoft Fabric and Fabric IQ"

-- Step 5: first load, then a nightly load; the two counts match
EXEC fin.load_fact_sales @days_back = 14;
SELECT COUNT(*) FROM fin.fact_sales;
EXEC fin.load_fact_sales @days_back = 3;
SELECT COUNT(*) FROM fin.fact_sales;

-- Step 6: margin by region
SELECT s.region,
       SUM(f.net_amount)  AS net_sales,
       SUM(f.cost_amount) AS cost,
       fin.margin_pct(SUM(f.net_amount), SUM(f.cost_amount)) AS margin_pct
FROM fin.fact_sales AS f
JOIN fin.dim_store AS s ON s.store_id = f.store_id
GROUP BY s.region
ORDER BY margin_pct DESC;

-- Step 7: clone, delete, compare
CREATE TABLE fin.fact_sales_frozen AS CLONE OF fin.fact_sales;
DELETE FROM fin.fact_sales WHERE store_id = 1;
SELECT (SELECT COUNT(*) FROM fin.fact_sales)        AS current_rows,
       (SELECT COUNT(*) FROM fin.fact_sales_frozen) AS frozen_rows;

-- Section 10.6: slowest queries of the last week
-- The slowest queries of the last week
SELECT TOP 10 start_time, total_elapsed_time_ms, command
FROM queryinsights.exec_requests_history
WHERE start_time >= DATEADD(day, -7, GETDATE())
ORDER BY total_elapsed_time_ms DESC;
