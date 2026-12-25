SELECT region, COUNT(DISTINCT store_id) AS stores, SUM(net_sales) AS net_sales
FROM dbo.daily_store_sales
GROUP BY region;
