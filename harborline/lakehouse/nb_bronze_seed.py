# nb_bronze_seed
# Runs in: a PySpark notebook attached to hl_bronze
# Built in: Labs 1, 3 and 6 of "Mastering Microsoft Fabric and Fabric IQ"
# Cells are marked with "# %%". Paste each cell into its own notebook cell, or open
# the file in VS Code with the Fabric extension.
# Creates the synthetic sample data: 120 stores, 200,000 point-of-sale rows over 14 days,
# and the supplier price list CSV.

# %% Lab 1: 120 synthetic stores
from pyspark.sql import functions as F

regions = F.array(F.lit("North"), F.lit("South"), F.lit("East"), F.lit("West"))

stores = (
    spark.range(1, 121)
    .withColumnRenamed("id", "store_id")
    .withColumn("store_name", F.concat(F.lit("Harborline #"), F.col("store_id")))
    .withColumn("region", F.element_at(regions, (F.col("store_id") % 4 + 1).cast("int")))
    .withColumn("opened_year", (F.lit(2005) + F.col("store_id") % 20).cast("int"))
)

stores.write.mode("overwrite").format("delta").saveAsTable("stores")
display(spark.table("stores").limit(5))

# %% Lab 3: two weeks of point-of-sale files
from pyspark.sql import functions as F

days = 14
pos = (
    spark.range(0, 200_000)
    .withColumnRenamed("id", "txn_id")
    .withColumn("store_id", (F.rand(seed=1) * 120 + 1).cast("int"))
    .withColumn("product_id", (F.rand(seed=2) * 5000 + 1).cast("int"))
    .withColumn("quantity", (F.rand(seed=3) * 4 + 1).cast("int"))
    .withColumn("unit_price", F.round(F.rand(seed=4) * 20 + 0.5, 2))
    .withColumn("sale_date", F.date_sub(F.current_date(), (F.rand(seed=5) * days).cast("int")))
)

pos.write.mode("overwrite").partitionBy("sale_date").parquet("Files/landing/pos")

# %% Lab 6: supplier price list (CSV)
import random

random.seed(7)
suppliers = ["  Northfield Farms", "Coastal Dairy ", "Bayview Bakery", "Harbor Fresh Produce"]
rows = ["product_id,supplier,unit_cost,valid_from"]
for pid in range(1, 5001):
    cost = 0 if pid % 97 == 0 else round(random.uniform(0.2, 15), 2)
    rows.append(f"{pid},{random.choice(suppliers)},{cost},2026-12-01")

path = "abfss://Harborline-Dev@onelake.dfs.fabric.microsoft.com/hl_bronze.Lakehouse/Files/reference/supplier_prices.csv"
notebookutils.fs.put(path, "\n".join(rows), True)
