SELECT TOP 5 store_id, SUM(net_sales) AS week_sales
FROM dbo.daily_store_sales
WHERE sale_date >= DATEADD(day, -7, CAST(GETDATE() AS date))
GROUP BY store_id
ORDER BY week_sales DESC;
