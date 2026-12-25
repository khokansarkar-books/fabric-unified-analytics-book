SELECT status, COUNT(*) AS orders, SUM(amount) AS revenue
FROM dbo.orders
GROUP BY status;
