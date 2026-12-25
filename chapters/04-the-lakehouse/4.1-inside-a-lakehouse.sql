-- A view in the SQL analytics endpoint of hl_gold
-- (assumes a Tables shortcut to stores in hl_gold, as in Lab 3)
CREATE VIEW reporting.v_store_sales AS
SELECT s.region, s.store_name, d.sale_date, d.net_sales
FROM dbo.daily_store_sales AS d
JOIN dbo.stores AS s ON s.store_id = d.store_id;
