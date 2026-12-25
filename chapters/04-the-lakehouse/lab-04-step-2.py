from delta.tables import DeltaTable
from pyspark.sql import functions as F

spark.sql("CREATE SCHEMA IF NOT EXISTS sales")

bronze_pos = "abfss://Harborline-Dev@onelake.dfs.fabric.microsoft.com/hl_bronze.Lakehouse/Files/landing/pos"

incoming = (
    spark.read.parquet(bronze_pos)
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
