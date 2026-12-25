# nb_silver_pos
# Runs in: a PySpark notebook attached to hl_silver
# Built in: Labs 4 and 5 of "Mastering Microsoft Fabric and Fabric IQ"
# Cells are marked with "# %%". Paste each cell into its own notebook cell, or open
# the file in VS Code with the Fabric extension.
# The first cell is the parameter cell (Toggle parameter cell in Fabric).
# The pipeline pl_nightly_load passes days_back.

# %% Parameters (Lab 5 step 1)
days_back = 14

# %% Load or merge bronze files into sales.transactions (Lab 4 step 2, with the Lab 5 filter)
from delta.tables import DeltaTable
from pyspark.sql import functions as F

spark.sql("CREATE SCHEMA IF NOT EXISTS sales")

bronze_pos = "abfss://Harborline-Dev@onelake.dfs.fabric.microsoft.com/hl_bronze.Lakehouse/Files/landing/pos"

incoming = (
    spark.read.parquet(bronze_pos)
    .filter(F.col("sale_date") >= F.date_sub(F.current_date(), days_back))
    .dropDuplicates(["txn_id"])
    .filter("quantity > 0 AND unit_price > 0")
    .withColumn("net_amount", F.round(F.col("quantity") * F.col("unit_price"), 2))
)

if not spark.catalog.tableExists("sales.transactions"):
    incoming.write.saveAsTable("sales.transactions")
else:
    (DeltaTable.forName(spark, "sales.transactions").alias("t")
        .merge(incoming.alias("s"), "t.txn_id = s.txn_id")
        .whenMatchedUpdateAll()
        .whenNotMatchedInsertAll()
        .execute())

print(spark.table("sales.transactions").count())
