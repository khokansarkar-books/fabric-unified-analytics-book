# nb_model_test
# Runs in: a PySpark notebook in Harborline-Dev
# Built in: Section 14.5 of "Mastering Microsoft Fabric and Fabric IQ"
# Cells are marked with "# %%". Paste each cell into its own notebook cell, or open
# the file in VS Code with the Fabric extension.
# Fails if the model Net Sales and the warehouse total disagree.

# %% Model vs warehouse
import sempy.fabric as fabric

model_value = fabric.evaluate_measure("Harborline Sales", "Net Sales").iloc[0, 0]
fact = "abfss://Harborline-Dev@onelake.dfs.fabric.microsoft.com/wh_finance.Warehouse/Tables/fin/fact_sales"
sql_value = spark.read.format("delta").load(fact).selectExpr("SUM(net_amount)").first()[0]

assert abs(model_value - float(sql_value)) < 0.01, f"Model {model_value} vs SQL {sql_value}"
