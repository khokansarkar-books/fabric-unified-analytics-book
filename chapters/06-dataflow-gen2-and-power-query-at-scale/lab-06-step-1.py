import random

random.seed(7)
suppliers = ["  Northfield Farms", "Coastal Dairy ", "Bayview Bakery", "Harbor Fresh Produce"]
rows = ["product_id,supplier,unit_cost,valid_from"]
for pid in range(1, 5001):
    cost = 0 if pid % 97 == 0 else round(random.uniform(0.2, 15), 2)
    rows.append(f"{pid},{random.choice(suppliers)},{cost},2026-12-01")

path = "abfss://Harborline-Dev@onelake.dfs.fabric.microsoft.com/hl_bronze.Lakehouse/Files/reference/supplier_prices.csv"
notebookutils.fs.put(path, "\n".join(rows), True)
