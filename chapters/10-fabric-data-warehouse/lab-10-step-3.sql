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
