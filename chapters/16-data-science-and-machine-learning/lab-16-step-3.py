import mlflow
from sklearn.metrics import mean_absolute_error

mlflow.set_experiment("hl_store_sales_forecast")

with mlflow.start_run(run_name="baseline_store_mean"):
    store_mean = train.groupby("store_id")["net_sales"].mean()
    baseline = test["store_id"].map(store_mean)
    mlflow.log_metric("test_mae", mean_absolute_error(test["net_sales"], baseline))
