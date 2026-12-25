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
