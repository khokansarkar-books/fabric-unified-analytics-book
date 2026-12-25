# pl_nightly_load (Lab 5)

Build the pipeline in the Fabric portal as Lab 5 describes. Fabric stores pipelines as JSON
that includes workspace and item IDs, so a copy here would not import into your workspace.

| Activity | Type | Runs | On |
|---|---|---|---|
| Merge POS to silver | Notebook | `nb_silver_pos`, base parameter `days_back` = `@pipeline().parameters.days_back` | start |
| Build gold | Notebook | `nb_gold_daily_sales` | success of Merge POS to silver |
| Refresh gold SQL metadata | Refresh SQL endpoint | `hl_gold` | success of Build gold |
| Alert on failure | Teams or Outlook | message in `alert_message.txt` | failure of Merge POS to silver |
| Alert on gold failure | Teams or Outlook | same message, activity name changed | failure of Build gold |
| Load supplier prices (Lab 6) | Dataflow | `df_supplier_prices` | start |

Pipeline parameter: `days_back` (Int), default 3. Schedule: nightly.

Expressions used in Chapter 5 are in `expressions.txt`.
