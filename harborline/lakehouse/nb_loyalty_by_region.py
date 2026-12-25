# nb_loyalty_by_region
# Runs in: a PySpark notebook attached to hl_silver
# Built in: Lab 11 step 6 of "Mastering Microsoft Fabric and Fabric IQ"
# Cells are marked with "# %%". Paste each cell into its own notebook cell, or open
# the file in VS Code with the Fabric extension.
# Needs the app_orders shortcut to sqldb_loyalty > orders.

# %% App orders by region
spark.sql("""
    SELECT s.region, COUNT(*) AS orders, ROUND(SUM(o.amount), 2) AS revenue
    FROM app_orders o JOIN stores s ON s.store_id = o.store_id
    GROUP BY s.region ORDER BY revenue DESC
""").show()
