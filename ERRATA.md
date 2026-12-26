# Errata and notes

For readers of *Mastering Microsoft Fabric and Fabric IQ*, January 2027 edition.

`chapters/` always holds the listings exactly as printed. Corrections are made in `harborline/` and listed here. When a later printing fixes a listing, `chapters/` is updated and the entry stays here, marked with the printing that fixed it, for readers with earlier copies.

## Corrections to printed listings

### Lab 19 step 1 and the nightly pipeline: the `region` column disappears

**Listings:** `chapters/19-security-and-governance/lab-19-step-1.py`, `chapters/04-the-lakehouse/lab-04-step-5.py`

Lab 19 adds a `region` column to `hl_gold.daily_store_sales`, and the `NorthManagers` row rule filters on it. But the pipeline from Lab 5 runs the Lab 4 gold notebook every night, and that notebook rebuilds `daily_store_sales` without `region`. After the next nightly run the column is gone or empty, so North managers see no rows.

**Fix:** build `region` in the gold notebook itself, so every nightly rebuild keeps it. [`harborline/lakehouse/nb_gold_daily_sales.py`](harborline/lakehouse/nb_gold_daily_sales.py) is the corrected notebook: it joins the stores table before writing, with `overwriteSchema` set. Paste it over the Lab 4 notebook's code; Lab 19 step 1 is then done. The next update of the book makes the same change to Lab 19 step 1.

### Lab 9 step 2: `fetchone()` fails on DuckDB 2.0

**Listing:** `chapters/09-python-notebooks-and-developer-workflow/lab-09-step-2.py`

DuckDB 2.0 removed `fetchone()` from the relations that `duckdb.sql()` returns, so the data-quality check stops with `AttributeError` where the notebook's DuckDB is 2.0 or later.

**Fix:** use `.fetchall()[0]`, which works on DuckDB 1.x and 2.x. [`harborline/lakehouse/nb_dq_gold_check.py`](harborline/lakehouse/nb_dq_gold_check.py) has the change.

## Pieces added to make files complete

- **`harborline/cicd/terraform/main.tf`:** the `terraform`, `provider "fabric"` and `variable "capacity_id"` blocks. The book prints only the workspace resource.
- **`harborline/realtime/nb_freezer_simulator.py`:** the Lab 12 simulator with the `freezer_key` field from Lab 13 step 7 already in the event.
- **`harborline/lakehouse/nb_silver_pos.py`:** the Lab 4 silver notebook with the Lab 5 parameter cell and `days_back` filter already applied.
- **File headers** saying where each file runs and which lab builds it.

## Not included

- **The pipeline as JSON.** Fabric pipeline JSON holds workspace and item IDs, so it would not import into your workspace. [`harborline/pipeline/pl_nightly_load.md`](harborline/pipeline/pl_nightly_load.md) lists its activities instead.
- **Reports, the semantic model definition, the ontology and the data agent as Fabric items.** These are built in the portal in Labs 14, 15 and 17; their DAX, TMDL, instructions and queries are here.
- **Three non-code blocks:** the tenant-to-items tree in section 1.1 and the two OneLake address examples in section 3.1.
- **The book text, the ebook or the PDF.** The book is on Amazon only.

## What has been tested

Tested on a local machine with open-source Spark 3.5, DuckDB, Polars, delta-rs, scikit-learn and MLflow 2.x, on 26 December 2026 (`pytest`, also run by GitHub Actions on every push):

- **All Python, JSON and Terraform files parse.** SQL files parse with sqlglot in the Spark or T-SQL dialect, except a few Fabric-only statements listed in `tests/test_parse.py` (materialized lake views, `OPTIMIZE ... VORDER`, warehouse clones, time travel and `OPENROWSET`). The TypeScript file was checked with the TypeScript compiler.
- **Labs 1, 3, 4, 8, 9, 11 and 16 run on local Spark** with Parquet tables in place of Delta, and give the book's numbers: 120 stores (30 per region), 200,000 sales over 14 days, a gold table of 1,680 rows that matches silver, materialized-view totals equal to the notebook's, and a forecast for 120 stores.
- **The Lab 4 merge** runs on a real Delta table with delta-rs: a second run leaves the count unchanged, and resent rows are updated.
- **Labs 6, 7, 9, 11 and 12 without Spark:** the supplier file gives 4,949 clean rows; open mirroring leaves 985 placed and 10 collected orders; `suggested_price(2.10, 35)` returns 3.23; the loyalty data gives 1,990 placed and 10 collected; the vector search ranks semi-skimmed milk, oat drink and butter; the simulator sends 4,800 readings and only freezer 37-1 breaches.

## What has not been tested here

- **Nothing in this repository has been run in a Fabric workspace by these tests.** Fabric's Spark runtime, Delta Lake, OneLake, notebookutils, SemPy, PREDICT, AI functions, User Data Functions hosting, mirroring and Activator were replaced with local equivalents or small fakes.
- **T-SQL** (warehouse and SQL database) is parsed, not run. The Lab 11 counts were checked by rebuilding the sample data in DuckDB.
- **KQL, DAX, TMDL, Power Query M, GQL and the Eventstream SQL operator** have no open-source parser and are not checked.
- **REST calls, the Fabric CLI, fabric-cicd and `terraform apply`** need a tenant and were not run.
