SELECT status, COUNT(*) AS orders
FROM orders
GROUP BY status;
