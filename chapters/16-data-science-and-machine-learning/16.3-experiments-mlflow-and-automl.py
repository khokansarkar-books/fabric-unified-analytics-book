import mlflow
from sklearn.ensemble import GradientBoostingRegressor
from sklearn.metrics import mean_absolute_error

mlflow.set_experiment("hl_store_sales_forecast")
mlflow.autolog()

with mlflow.start_run(run_name="gbr_depth3"):
    model = GradientBoostingRegressor(n_estimators=200, max_depth=3, random_state=42)
    model.fit(X_train, y_train)
    mlflow.log_metric("test_mae", mean_absolute_error(y_test, model.predict(X_test)))
