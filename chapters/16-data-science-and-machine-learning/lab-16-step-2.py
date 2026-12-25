import pandas as pd

daily = spark.table("daily_store_sales").toPandas()
daily["sale_date"] = pd.to_datetime(daily["sale_date"])
daily["store_id"] = daily["store_id"].astype("int32")
daily["dow"] = daily["sale_date"].dt.dayofweek.astype("int32")

cut = daily["sale_date"].max() - pd.Timedelta(days=3)
train, test = daily[daily.sale_date <= cut], daily[daily.sale_date > cut]
features = ["store_id", "dow"]
print(len(train), len(test))
