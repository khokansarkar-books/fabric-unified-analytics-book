-- sqldb_loyalty: loyalty app database
-- Runs in: the sqldb_loyalty SQL database query editor
-- Built in: Lab 11 of "Mastering Microsoft Fabric and Fabric IQ"

-- Step 2: tables
CREATE TABLE dbo.members (
    member_id      INT PRIMARY KEY,
    name           NVARCHAR(100) NOT NULL,
    home_store_id  INT NOT NULL,
    joined_on      DATE NOT NULL
);

CREATE TABLE dbo.orders (
    order_id   INT PRIMARY KEY,
    member_id  INT NOT NULL REFERENCES dbo.members(member_id),
    store_id   INT NOT NULL,
    status     VARCHAR(20) NOT NULL DEFAULT 'placed',
    amount     DECIMAL(10, 2) NOT NULL,
    placed_at  DATETIME2 NOT NULL
);

-- Step 3: sample data (250 members, 2,000 orders)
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

-- Step 4: the app marks ten orders as collected
BEGIN TRANSACTION;
UPDATE dbo.orders SET status = 'collected' WHERE order_id BETWEEN 1 AND 10;
COMMIT;
