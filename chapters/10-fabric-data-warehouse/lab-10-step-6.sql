SELECT s.region,
       SUM(f.net_amount)  AS net_sales,
       SUM(f.cost_amount) AS cost,
       fin.margin_pct(SUM(f.net_amount), SUM(f.cost_amount)) AS margin_pct
FROM fin.fact_sales AS f
JOIN fin.dim_store AS s ON s.store_id = f.store_id
GROUP BY s.region
ORDER BY margin_pct DESC;
