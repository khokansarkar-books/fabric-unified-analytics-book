-- What happened to this table, and when?
DESCRIBE HISTORY sales.transactions;

-- Read the table as it was at version 3, or at a point in time
SELECT COUNT(*) FROM sales.transactions VERSION AS OF 3;
SELECT COUNT(*) FROM sales.transactions TIMESTAMP AS OF '2026-12-10 06:00:00';

-- Roll back a bad load
RESTORE TABLE sales.transactions TO VERSION AS OF 3;
