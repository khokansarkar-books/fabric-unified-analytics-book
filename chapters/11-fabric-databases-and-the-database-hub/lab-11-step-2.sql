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
