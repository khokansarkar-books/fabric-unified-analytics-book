(incoming.write
    .mode("append")
    .option("mergeSchema", "true")
    .saveAsTable("sales.transactions"))
