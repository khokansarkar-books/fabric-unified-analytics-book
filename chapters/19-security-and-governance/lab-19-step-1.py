from pyspark.sql import functions as F

silver = "abfss://Harborline-Dev@onelake.dfs.fabric.microsoft.com/hl_silver.Lakehouse/Tables/sales/transactions"
stores = "abfss://Harborline-Dev@onelake.dfs.fabric.microsoft.com/hl_bronze.Lakehouse/Tables/dbo/stores"

regions = spark.read.format("delta").load(stores).select("store_id", "region")

daily = (
    spark.read.format("delta").load(silver)
    .groupBy("store_id", "sale_date")
    .agg(F.sum("net_amount").alias("net_sales"), F.count("*").alias("txn_count"))
    .join(regions, "store_id", "left")
)

(daily.write.mode("overwrite").option("overwriteSchema", "true")
    .saveAsTable("daily_store_sales"))

spark.sql("ALTER TABLE daily_store_sales SET TBLPROPERTIES ('delta.parquet.vorder.enabled' = 'true')")
spark.sql("OPTIMIZE daily_store_sales VORDER")

display(spark.sql("SELECT region, COUNT(DISTINCT store_id) AS stores FROM daily_store_sales GROUP BY region"))
