-- Loyalty orders check
-- Runs in: the SQL analytics endpoint of sqldb_loyalty
-- Built in: Lab 11 step 5 of "Mastering Microsoft Fabric and Fabric IQ"
-- Expected: placed 1,990 and collected 10.

SELECT status, COUNT(*) AS orders, SUM(amount) AS revenue
FROM dbo.orders
GROUP BY status;
