MERGE INTO sales.transactions AS t
USING staged_pos AS s
ON t.txn_id = s.txn_id
WHEN MATCHED THEN UPDATE SET *
WHEN NOT MATCHED THEN INSERT *;
