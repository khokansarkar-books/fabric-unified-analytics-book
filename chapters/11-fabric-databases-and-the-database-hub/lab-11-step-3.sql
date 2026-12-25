WITH n AS (
    SELECT TOP (2000) ROW_NUMBER() OVER (ORDER BY (SELECT NULL)) AS i
    FROM sys.all_objects AS a CROSS JOIN sys.all_objects AS b
)
INSERT INTO dbo.members (member_id, name, home_store_id, joined_on)
SELECT i, CONCAT('Member ', i), (i % 120) + 1, DATEADD(day, -i, '2026-12-01')
FROM n WHERE i <= 250;

WITH n AS (
    SELECT TOP (2000) ROW_NUMBER() OVER (ORDER BY (SELECT NULL)) AS i
    FROM sys.all_objects AS a CROSS JOIN sys.all_objects AS b
)
INSERT INTO dbo.orders (order_id, member_id, store_id, amount, placed_at)
SELECT i, (i % 250) + 1, (i % 120) + 1, 5 + (i % 40) * 1.25,
       DATEADD(minute, -i * 7, SYSUTCDATETIME())
FROM n;
