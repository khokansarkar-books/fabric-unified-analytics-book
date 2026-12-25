from delta.tables import DeltaTable

incoming = (
    spark.read.parquet("Files/landing/pos")
    .dropDuplicates(["txn_id"])
    .filter("quantity > 0 AND unit_price > 0")
)

target = DeltaTable.forName(spark, "sales.transactions")

(target.alias("t")
    .merge(incoming.alias("s"), "t.txn_id = s.txn_id")
    .whenMatchedUpdateAll()
    .whenNotMatchedInsertAll()
    .execute())
