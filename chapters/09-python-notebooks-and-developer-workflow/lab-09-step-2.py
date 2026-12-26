import duckdb

check = duckdb.sql("""
    WITH nb AS (SELECT SUM(net_sales) AS total
                FROM delta_scan('/lakehouse/default/Tables/dbo/daily_store_sales')),
         mv AS (SELECT SUM(net_sales) AS total
                FROM delta_scan('/lakehouse/default/Tables/mlv/daily_store_sales'))
    SELECT nb.total AS notebook_total, mv.total AS view_total,
           ABS(nb.total - mv.total) AS diff
    FROM nb, mv
""").fetchall()[0]

notebook_total, view_total, diff = check
print(f"notebook={notebook_total:,.2f} view={view_total:,.2f} diff={diff:,.2f}")

if diff > 0.01:
    raise ValueError(f"Gold tables disagree by {diff:,.2f}")

notebookutils.notebook.exit("OK")
