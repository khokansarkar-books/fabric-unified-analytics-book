SELECT region, COUNT(*) AS store_count
FROM stores
GROUP BY region
ORDER BY region;
