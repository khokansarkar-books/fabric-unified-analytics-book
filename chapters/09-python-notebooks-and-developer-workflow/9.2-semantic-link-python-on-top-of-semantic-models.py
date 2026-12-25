import sempy.fabric as fabric

# What semantic models can I see in this workspace?
fabric.list_datasets()

# Read a table from a model into a pandas-compatible FabricDataFrame
stores = fabric.read_table("Harborline Sales", "Store")

# Evaluate a measure, grouped by columns, exactly as Power BI would
margin_by_region = fabric.evaluate_measure(
    "Harborline Sales",
    measure="Gross Margin %",
    groupby_columns=["Store[region]"],
)

# Or run any DAX query
fabric.evaluate_dax("Harborline Sales", "EVALUATE TOPN(5, VALUES('Product'[Category]))")
