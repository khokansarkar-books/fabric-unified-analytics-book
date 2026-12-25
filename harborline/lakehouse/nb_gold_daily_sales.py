# nb_gold_daily_sales
# Runs in: a PySpark notebook attached to hl_gold
# Built in: Labs 4 and 19 of "Mastering Microsoft Fabric and Fabric IQ"
# Cells are marked with "# %%". Paste each cell into its own notebook cell, or open
# the file in VS Code with the Fabric extension.
# Changed from the printed Lab 4 listing: the region column from Lab 19 is built here,
# so the nightly rebuild keeps it. See ERRATA.md.

# %% Build gold daily_store_sales from silver
from pyspark.sql import functions as F

silver = "abfss://Harborline-Dev@onelake.dfs.fabric.microsoft.com/hl_silver.Lakehouse/Tables/sales/transactions"

daily = (
    spark.read.format("delta").load(silver)
    .groupBy("store_id", "sale_date")
    .agg(F.sum("net_amount").alias("net_sales"), F.count("*").alias("txn_count"))
)

# Lab 19 adds region for OneLake security. Building it here keeps it after every nightly run.
stores = (spark.read.format("delta")
    .load("abfss://Harborline-Dev@onelake.dfs.fabric.microsoft.com/hl_bronze.Lakehouse/Tables/dbo/stores")
    .select("store_id", "region"))
daily = daily.join(stores, "store_id", "left")

daily.write.mode("overwrite").option("overwriteSchema", "true").saveAsTable("daily_store_sales")

spark.sql("ALTER TABLE daily_store_sales SET TBLPROPERTIES ('delta.parquet.vorder.enabled' = 'true')")
spark.sql("OPTIMIZE daily_store_sales VORDER")
