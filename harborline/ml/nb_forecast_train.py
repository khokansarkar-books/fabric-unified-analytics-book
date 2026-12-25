# nb_forecast_train
# Runs in: a PySpark notebook attached to hl_gold, with env_etl
# Built in: Lab 16 of "Mastering Microsoft Fabric and Fabric IQ"
# Cells are marked with "# %%". Paste each cell into its own notebook cell, or open
# the file in VS Code with the Fabric extension.

# %% Step 2: features and a train/test split
import pandas as pd

daily = spark.table("daily_store_sales").toPandas()
daily["sale_date"] = pd.to_datetime(daily["sale_date"])
daily["store_id"] = daily["store_id"].astype("int32")
daily["dow"] = daily["sale_date"].dt.dayofweek.astype("int32")

cut = daily["sale_date"].max() - pd.Timedelta(days=3)
train, test = daily[daily.sale_date <= cut], daily[daily.sale_date > cut]
features = ["store_id", "dow"]
print(len(train), len(test))

# %% Step 3: naive baseline
import mlflow
from sklearn.metrics import mean_absolute_error

mlflow.set_experiment("hl_store_sales_forecast")

with mlflow.start_run(run_name="baseline_store_mean"):
    store_mean = train.groupby("store_id")["net_sales"].mean()
    baseline = test["store_id"].map(store_mean)
    mlflow.log_metric("test_mae", mean_absolute_error(test["net_sales"], baseline))

# %% Step 4: gradient boosting, logged and registered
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

# %% Step 7: score tomorrow with PREDICT
from synapse.ml.predict import MLFlowTransformer

tomorrow = daily["sale_date"].max() + pd.Timedelta(days=1)
future = spark.createDataFrame(pd.DataFrame({
    "store_id": pd.Series(range(1, 121), dtype="int32"),
    "dow": pd.Series([tomorrow.dayofweek] * 120, dtype="int32"),
}))

scorer = MLFlowTransformer(inputCols=features, outputCol="predicted_sales",
                           modelName="hl_store_sales_forecast", modelVersion=1)
scorer.transform(future).write.mode("overwrite").saveAsTable("store_sales_forecast")
display(spark.table("store_sales_forecast").limit(5))
