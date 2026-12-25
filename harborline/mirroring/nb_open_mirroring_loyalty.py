# nb_open_mirroring_loyalty
# Runs in: any PySpark notebook
# Built in: Lab 7 of "Mastering Microsoft Fabric and Fabric IQ"
# Cells are marked with "# %%". Paste each cell into its own notebook cell, or open
# the file in VS Code with the Fabric extension.
# Paste the landing zone URL of the mir_loyalty mirrored database before running.

# %% Metadata file and initial snapshot of 1,000 orders (step 3)
import json
import pandas as pd

landing = "<paste your landing zone URL here>"
table = f"{landing}/orders"

notebookutils.fs.put(f"{table}/_metadata.json", json.dumps({"keyColumns": ["order_id"]}), True)

def write_batch(df, seq):
    local = f"/tmp/{seq:020d}.parquet"
    df.to_parquet(local, index=False)
    notebookutils.fs.cp(f"file:{local}", f"{table}/{seq:020d}.parquet")

snapshot = pd.DataFrame({
    "order_id": range(1, 1001),
    "member_id": [i % 250 + 1 for i in range(1000)],
    "store_id": [i % 120 + 1 for i in range(1000)],
    "status": "placed",
    "amount": [round(5 + (i % 40) * 1.25, 2) for i in range(1000)],
})
snapshot["__rowMarker__"] = 0      # 0 = insert
write_batch(snapshot, 1)

# %% Second batch: 10 updates and 5 deletes (step 5)
updates = snapshot.iloc[0:10].copy()
updates["status"] = "collected"
updates["__rowMarker__"] = 1      # 1 = update

deletes = snapshot.iloc[995:1000].copy()
deletes["__rowMarker__"] = 2      # 2 = delete

write_batch(pd.concat([updates, deletes]), 2)
