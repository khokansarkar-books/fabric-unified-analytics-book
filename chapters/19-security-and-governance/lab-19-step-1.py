stores = (spark.read.format("delta")
    .load("abfss://Harborline-Dev@onelake.dfs.fabric.microsoft.com/hl_bronze.Lakehouse/Tables/dbo/stores")
    .select("store_id", "region"))

daily = spark.table("daily_store_sales")
if "region" in daily.columns:
    daily = daily.drop("region")

(daily.join(stores, "store_id", "left")
    .write.mode("overwrite").option("overwriteSchema", "true")
    .saveAsTable("daily_store_sales"))

display(spark.sql("SELECT region, COUNT(DISTINCT store_id) AS stores FROM daily_store_sales GROUP BY region"))
