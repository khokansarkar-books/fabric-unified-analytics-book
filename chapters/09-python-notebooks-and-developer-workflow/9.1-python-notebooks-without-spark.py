import duckdb
import polars as pl

# Read a gold Delta table with DuckDB SQL
top_stores = duckdb.sql("""
    SELECT store_id, SUM(net_sales) AS week_sales
    FROM delta_scan('/lakehouse/default/Tables/dbo/daily_store_sales')
    WHERE sale_date >= current_date - INTERVAL 7 DAY
    GROUP BY store_id
    ORDER BY week_sales DESC
    LIMIT 5
""").pl()

# Write a small result back as a Delta table with Polars
top_stores.write_delta("/lakehouse/default/Tables/dbo/top_stores_7d", mode="overwrite")
