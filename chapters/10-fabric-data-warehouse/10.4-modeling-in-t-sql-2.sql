CREATE PROCEDURE fin.load_fact_sales AS
BEGIN
    BEGIN TRANSACTION;

    DELETE FROM fin.fact_sales
    WHERE sale_date >= DATEADD(day, -3, CAST(GETDATE() AS date));

    INSERT INTO fin.fact_sales (sale_date, store_id, product_key, quantity, net_amount, cost_amount)
    SELECT t.sale_date, t.store_id, p.product_key, t.quantity, t.net_amount,
           t.quantity * p.unit_cost
    FROM hl_silver.sales.transactions AS t
    JOIN fin.dim_product AS p ON p.product_id = t.product_id
    WHERE t.sale_date >= DATEADD(day, -3, CAST(GETDATE() AS date));

    COMMIT;
END;
