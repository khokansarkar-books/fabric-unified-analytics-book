SELECT store_id, SUM(net_amount) AS net_sales
FROM fin.fact_sales
GROUP BY store_id
OPTION (FOR TIMESTAMP AS OF '2026-12-10T06:00:00');
