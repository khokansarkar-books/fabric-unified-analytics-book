import sempy.fabric as fabric

model_value = fabric.evaluate_measure("Harborline Sales", "Net Sales").iloc[0, 0]
fact = "abfss://Harborline-Dev@onelake.dfs.fabric.microsoft.com/wh_finance.Warehouse/Tables/fin/fact_sales"
sql_value = spark.read.format("delta").load(fact).selectExpr("SUM(net_amount)").first()[0]

assert abs(model_value - float(sql_value)) < 0.01, f"Model {model_value} vs SQL {sql_value}"
