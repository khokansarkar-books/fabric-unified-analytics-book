from sklearn.ensemble import GradientBoostingRegressor
from mlflow.models import infer_signature

with mlflow.start_run(run_name="gbr_depth3"):
    model = GradientBoostingRegressor(n_estimators=200, max_depth=3, random_state=42)
    model.fit(train[features], train["net_sales"])
    mae = mean_absolute_error(test["net_sales"], model.predict(test[features]))
    mlflow.log_params({"n_estimators": 200, "max_depth": 3})
    mlflow.log_metric("test_mae", mae)
    mlflow.sklearn.log_model(
        model, "model",
        signature=infer_signature(train[features], model.predict(train[features])),
        registered_model_name="hl_store_sales_forecast",
    )
