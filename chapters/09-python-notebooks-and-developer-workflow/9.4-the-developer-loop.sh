fab ls "Harborline-Dev.Workspace"
fab job run "Harborline-Dev.Workspace/pl_nightly_load.DataPipeline"
fab cp ./supplier_prices.csv "Harborline-Dev.Workspace/hl_bronze.Lakehouse/Files/reference/"
fab export "Harborline-Dev.Workspace/nb_silver_pos.Notebook" -o ./export
