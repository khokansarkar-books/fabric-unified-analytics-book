# Run one notebook and get its exit value
result = notebookutils.notebook.run("nb_silver_pos", 600, {"days_back": 3})

# Run several notebooks as a dependency graph, in parallel where possible
dag = {
    "activities": [
        {"name": "silver_pos", "path": "nb_silver_pos", "args": {"days_back": 3}},
        {"name": "silver_prices", "path": "nb_silver_prices"},
        {"name": "gold_daily", "path": "nb_gold_daily_sales",
         "dependencies": ["silver_pos", "silver_prices"]},
    ],
    "concurrency": 3,
    "timeoutInSeconds": 3600,
}
notebookutils.notebook.runMultiple(dag)
