# The Harborline platform

The book's listings, assembled into one file per Fabric item, in the order the labs build them. Workspace: `Harborline-Dev`.

Notebook files (`nb_*.py`) are plain Python with `# %%` cell markers. Paste each cell into its own notebook cell, or open the file in VS Code with the Fabric extension. Where a file differs from the printed listing, its header says so and [`../ERRATA.md`](../ERRATA.md) explains why.

| Lab | Fabric item | File | Runs in |
|---|---|---|---|
| 1, 3, 6 | Notebook `nb_bronze_seed` | [`lakehouse/nb_bronze_seed.py`](lakehouse/nb_bronze_seed.py) | PySpark, attached to `hl_bronze` |
| 2 | Workspace `Harborline-Test` | [`admin/create_test_workspace.sh`](admin/create_test_workspace.sh) | your terminal, with `FABRIC_TOKEN` set |
| 4, 5 | Notebook `nb_silver_pos` | [`lakehouse/nb_silver_pos.py`](lakehouse/nb_silver_pos.py) | PySpark, attached to `hl_silver` |
| 4, 19 | Notebook `nb_gold_daily_sales` | [`lakehouse/nb_gold_daily_sales.py`](lakehouse/nb_gold_daily_sales.py) | PySpark, attached to `hl_gold` |
| 4 | Gold table maintenance | [`lakehouse/table_maintenance.sql`](lakehouse/table_maintenance.sql) | Spark SQL, `hl_gold` |
| 5 | Pipeline `pl_nightly_load` | [`pipeline/pl_nightly_load.md`](pipeline/pl_nightly_load.md), [`expressions.txt`](pipeline/expressions.txt), [`alert_message.txt`](pipeline/alert_message.txt) | pipeline editor |
| 6 | Dataflow `df_supplier_prices` | [`dataflow/df_supplier_prices.pq`](dataflow/df_supplier_prices.pq) | Dataflow Gen2, Advanced editor |
| 7 | Mirrored database `mir_loyalty` | [`mirroring/nb_open_mirroring_loyalty.py`](mirroring/nb_open_mirroring_loyalty.py), [`_metadata.json`](mirroring/_metadata.json), [`checks.sql`](mirroring/checks.sql) | any PySpark notebook; SQL analytics endpoint |
| 8 | Materialized lake views in `hl_gold` | [`lakehouse/mlv_gold.sql`](lakehouse/mlv_gold.sql) | Spark SQL, `hl_gold` with `env_etl` |
| 9 | Notebook `nb_dq_gold_check` | [`lakehouse/nb_dq_gold_check.py`](lakehouse/nb_dq_gold_check.py) | Python notebook, `hl_gold` |
| 9 | User Data Functions `hl_pricing` | [`functions/hl_pricing/function_app.py`](functions/hl_pricing/function_app.py) | User Data Functions item |
| 9, 20 | Fabric CLI | [`cicd/fab_cli.sh`](cicd/fab_cli.sh) | your terminal |
| 10 | Warehouse `wh_finance` | [`warehouse/wh_finance.sql`](warehouse/wh_finance.sql), [`wh_finance_checks.sql`](warehouse/wh_finance_checks.sql) | warehouse query editor |
| 11 | SQL database `sqldb_loyalty` | [`sqldb/sqldb_loyalty.sql`](sqldb/sqldb_loyalty.sql), [`vector_search.sql`](sqldb/vector_search.sql), [`checks.sql`](sqldb/checks.sql) | database query editor; SQL analytics endpoint |
| 11 | Notebook `nb_loyalty_by_region` | [`lakehouse/nb_loyalty_by_region.py`](lakehouse/nb_loyalty_by_region.py) | PySpark, `hl_silver` |
| 12 | Eventstream `es_freezers` | [`realtime/es_freezers_avg5m.sql`](realtime/es_freezers_avg5m.sql) | eventstream SQL operator |
| 12, 13 | KQL database `eh_coldchain` | [`realtime/eh_coldchain.kql`](realtime/eh_coldchain.kql), [`queries.kql`](realtime/queries.kql) | KQL queryset |
| 12, 13 | Notebook `nb_freezer_simulator` | [`realtime/nb_freezer_simulator.py`](realtime/nb_freezer_simulator.py) | Python notebook |
| 14, 15 | Semantic model `Harborline Sales` | [`semantic-model/`](semantic-model/): measures, calculation group, RLS roles, TMDL, check query, `nb_model_test.py` | model editor; DAX query view; PySpark |
| 16 | Notebook `nb_forecast_train` | [`ml/nb_forecast_train.py`](ml/nb_forecast_train.py) | PySpark, `hl_gold` with `env_etl` |
| 16 | AI functions | [`ml/nb_ai_functions.py`](ml/nb_ai_functions.py) | notebook with AI functions |
| 17 | Data agent `Ask Harborline` | [`agents/ask_harborline_instructions.txt`](agents/ask_harborline_instructions.txt), [`example_query_breaches.kql`](agents/example_query_breaches.kql), [`nb_agent_evaluation.py`](agents/nb_agent_evaluation.py), [`graph_queries.gql`](agents/graph_queries.gql) | data agent editor; notebook; graph query editor |
| 18 | Fabric App (Rayfin) and MCP | [`apps/rayfin/data/FreezerIncident.ts`](apps/rayfin/data/FreezerIncident.ts), [`agents/mcp.json`](agents/mcp.json) | Rayfin project; MCP client |
| 20 | Release and platform | [`cicd/release.py`](cicd/release.py), [`cicd/terraform/main.tf`](cicd/terraform/main.tf) | CI/CD pipeline; Terraform |

Labs 14, 15, 17, 18, 19 and 20 are mostly portal steps (model editor, report, OneLake security roles, Git integration). Their code is here; the clicks are in the book.

Replace the placeholders before running: `<your-capacity-id>`, `<paste your landing zone URL here>`, `<paste the connection string here>` and `<Harborline-Test workspace ID>`. Never commit real connection strings or tokens.
