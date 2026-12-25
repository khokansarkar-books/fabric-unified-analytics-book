# The shortcut behaves like a local table
spark.sql("SELECT region, COUNT(*) AS stores FROM stores GROUP BY region").show()

# Files in another lakehouse can be read by their OneLake path
bronze_pos = "abfss://Harborline-Dev@onelake.dfs.fabric.microsoft.com/hl_bronze.Lakehouse/Files/landing/pos"
(spark.read.parquet(bronze_pos)
    .groupBy("sale_date").count()
    .orderBy("sale_date")
    .show())
