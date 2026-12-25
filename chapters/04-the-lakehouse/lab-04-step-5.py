from pyspark.sql import functions as F

silver = "abfss://Harborline-Dev@onelake.dfs.fabric.microsoft.com/hl_silver.Lakehouse/Tables/sales/transactions"

daily = (
    spark.read.format("delta").load(silver)
    .groupBy("store_id", "sale_date")
    .agg(F.sum("net_amount").alias("net_sales"), F.count("*").alias("txn_count"))
)

daily.write.mode("overwrite").saveAsTable("daily_store_sales")

spark.sql("ALTER TABLE daily_store_sales SET TBLPROPERTIES ('delta.parquet.vorder.enabled' = 'true')")
spark.sql("OPTIMIZE daily_store_sales VORDER")
