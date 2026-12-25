CREATE TABLE fin.fact_sales (
    sale_date    DATE,
    store_id     INT,
    product_key  BIGINT,
    quantity     INT,
    net_amount   DECIMAL(12, 2),
    cost_amount  DECIMAL(12, 2)
)
WITH (CLUSTER BY (sale_date, store_id));
