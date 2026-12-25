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
