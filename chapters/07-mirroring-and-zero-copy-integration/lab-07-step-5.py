updates = snapshot.iloc[0:10].copy()
updates["status"] = "collected"
updates["__rowMarker__"] = 1      # 1 = update

deletes = snapshot.iloc[995:1000].copy()
deletes["__rowMarker__"] = 2      # 2 = delete

write_batch(pd.concat([updates, deletes]), 2)
