incoming = (
    spark.read.parquet(bronze_pos)
    .filter(F.col("sale_date") >= F.date_sub(F.current_date(), days_back))
    .dropDuplicates(["txn_id"])
    .filter("quantity > 0 AND unit_price > 0")
    .withColumn("net_amount", F.round(F.col("quantity") * F.col("unit_price"), 2))
)
