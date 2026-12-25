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
