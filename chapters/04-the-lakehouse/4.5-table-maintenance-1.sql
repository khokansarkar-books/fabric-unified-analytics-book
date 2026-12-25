ALTER TABLE dbo.daily_store_sales
SET TBLPROPERTIES ('delta.parquet.vorder.enabled' = 'true');
