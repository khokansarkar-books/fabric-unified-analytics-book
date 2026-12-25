-- Table maintenance for gold tables
-- Runs in: Spark SQL in a notebook attached to hl_gold
-- Built in: Section 4.5 of "Mastering Microsoft Fabric and Fabric IQ"

ALTER TABLE dbo.daily_store_sales
SET TBLPROPERTIES ('delta.parquet.vorder.enabled' = 'true');

OPTIMIZE dbo.daily_store_sales VORDER;
VACUUM dbo.daily_store_sales RETAIN 168 HOURS;
