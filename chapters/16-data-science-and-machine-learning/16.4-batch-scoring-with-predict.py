from synapse.ml.predict import MLFlowTransformer

scorer = MLFlowTransformer(
    inputCols=["store_id", "dow"],
    outputCol="predicted_sales",
    modelName="hl_store_sales_forecast",
    modelVersion=1,
)

forecast = scorer.transform(features_for_tomorrow)
forecast.write.mode("overwrite").saveAsTable("store_sales_forecast")
