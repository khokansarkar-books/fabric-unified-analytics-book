CREATE TABLE fin.dim_product (
    product_key   BIGINT IDENTITY,
    product_id    INT            NOT NULL,   -- the source system's ID
    supplier      VARCHAR(100)   NOT NULL,
    unit_cost     DECIMAL(10, 2) NOT NULL,
    valid_from    DATE           NOT NULL
);
