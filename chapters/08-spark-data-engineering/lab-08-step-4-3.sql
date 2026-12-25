%%sql
CREATE MATERIALIZED LAKE VIEW IF NOT EXISTS mlv.weekly_region_sales
AS
SELECT s.region, date_trunc('week', d.sale_date) AS week_start,
       SUM(d.net_sales) AS net_sales
FROM mlv.daily_store_sales AS d
JOIN dbo.stores AS s ON s.store_id = d.store_id
GROUP BY s.region, date_trunc('week', d.sale_date);
