-- Mirrored orders check
-- Runs in: the SQL analytics endpoint of mir_loyalty
-- Built in: Lab 7 step 6 of "Mastering Microsoft Fabric and Fabric IQ"
-- Expected after step 5: collected 10, placed 985.

SELECT status, COUNT(*) AS orders
FROM orders
GROUP BY status;
