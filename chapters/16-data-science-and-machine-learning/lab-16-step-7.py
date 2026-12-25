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
