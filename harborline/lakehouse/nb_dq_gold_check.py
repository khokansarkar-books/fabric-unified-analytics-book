# nb_dq_gold_check
# Runs in: a Python notebook (no Spark) attached to hl_gold
# Built in: Lab 9 of "Mastering Microsoft Fabric and Fabric IQ"
# Cells are marked with "# %%". Paste each cell into its own notebook cell, or open
# the file in VS Code with the Fabric extension.
# Changed from the printed listing: fetchall()[0] in place of fetchone(), which DuckDB 2.0
# removed from relations. It works on DuckDB 1.x too. See ERRATA.md.

# %% Compare the notebook gold table with the materialized lake view
import duckdb

check = duckdb.sql("""
    WITH nb AS (SELECT SUM(net_sales) AS total
                FROM delta_scan('/lakehouse/default/Tables/dbo/daily_store_sales')),
         mv AS (SELECT SUM(net_sales) AS total
                FROM delta_scan('/lakehouse/default/Tables/mlv/daily_store_sales'))
    SELECT nb.total AS notebook_total, mv.total AS view_total,
           ABS(nb.total - mv.total) AS diff
    FROM nb, mv
""").fetchall()[0]   # fetchone() is gone in DuckDB 2.0

notebook_total, view_total, diff = check
print(f"notebook={notebook_total:,.2f} view={view_total:,.2f} diff={diff:,.2f}")

if diff > 0.01:
    raise ValueError(f"Gold tables disagree by {diff:,.2f}")

notebookutils.notebook.exit("OK")
