-- wh_finance: finance star schema
-- Runs in: the wh_finance Warehouse query editor
-- Built in: Lab 10 of "Mastering Microsoft Fabric and Fabric IQ"
-- Run in order. GO separates batches: run the part before it first, or run the statements one by one.

-- Step 2: schema, store and date dimensions
CREATE SCHEMA fin;
GO

CREATE TABLE fin.dim_store AS
SELECT store_id, store_name, region
FROM hl_silver.dbo.stores;

CREATE TABLE fin.dim_date AS
SELECT DISTINCT sale_date AS date_key,
       YEAR(sale_date)            AS year_num,
       MONTH(sale_date)           AS month_num,
       DATENAME(weekday, sale_date) AS weekday_name
FROM hl_silver.sales.transactions;

GO

-- Step 3: product dimension with an IDENTITY key
CREATE TABLE fin.dim_product (
    product_key  BIGINT IDENTITY,
    product_id   INT            NOT NULL,
    supplier     VARCHAR(100)   NOT NULL,
    unit_cost    DECIMAL(10, 2) NOT NULL,
    valid_from   DATE           NOT NULL
);

INSERT INTO fin.dim_product (product_id, supplier, unit_cost, valid_from)
SELECT product_id, supplier, unit_cost, valid_from
FROM hl_silver.ref.supplier_prices;

GO

-- Step 4: clustered fact table (section 10.6)
CREATE TABLE fin.fact_sales (
    sale_date    DATE,
    store_id     INT,
    product_key  BIGINT,
    quantity     INT,
    net_amount   DECIMAL(12, 2),
    cost_amount  DECIMAL(12, 2)
)
WITH (CLUSTER BY (sale_date, store_id));

GO

-- Step 4: load procedure
CREATE PROCEDURE fin.load_fact_sales @days_back INT AS
BEGIN
    DECLARE @from DATE = DATEADD(day, -@days_back, CAST(GETDATE() AS date));

    BEGIN TRANSACTION;
    DELETE FROM fin.fact_sales WHERE sale_date >= @from;

    INSERT INTO fin.fact_sales (sale_date, store_id, product_key, quantity, net_amount, cost_amount)
    SELECT t.sale_date, t.store_id, p.product_key, t.quantity, t.net_amount,
           t.quantity * p.unit_cost
    FROM hl_silver.sales.transactions AS t
    JOIN fin.dim_product AS p ON p.product_id = t.product_id
    WHERE t.sale_date >= @from;
    COMMIT;
END;

GO

-- Step 6: margin function (section 10.4)
CREATE FUNCTION fin.margin_pct (@net DECIMAL(12, 2), @cost DECIMAL(12, 2))
RETURNS DECIMAL(6, 2)
AS
BEGIN
    RETURN CASE WHEN @net = 0 THEN NULL ELSE 100.0 * (@net - @cost) / @net END;
END;

GO
