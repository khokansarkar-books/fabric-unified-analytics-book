"""Labs 1, 3, 4, 8, 9 and 11 on local Spark, Parquet and DuckDB.

Substitutions, the same in every test:
- OneLake paths (abfss://...) and lakehouse-relative paths become local folders.
- format("delta") becomes format("parquet"): open-source Spark here has no Delta Lake jars.
- The Delta MERGE branch is not run here (the first load takes the saveAsTable branch);
  merge behaviour is checked with delta-rs in test_delta_merge.py.
- OPTIMIZE ... VORDER is Fabric-only and is skipped.
- Materialized lake views are created as plain tables from the printed SELECT, with the
  ON MISMATCH DROP constraint applied as a WHERE clause.
- DuckDB's delta_scan() becomes read_parquet() over the same table folder.
"""
import re
import sys

import pytest

from conftest import ONELAKE, PROJECT, chapter_file, fake_notebookutils, install_module, run, source



class _NoDelta:
    @staticmethod
    def forName(*a, **k):
        raise AssertionError("the merge branch should not run on the first load")


@pytest.fixture(scope="module")
def lake(spark, tmp_path_factory):
    """Run the bronze, silver and gold notebooks once, in lab order."""
    wh = spark._harborline_wh
    root = tmp_path_factory.mktemp("onelake")
    pos = root / "hl_bronze" / "Files" / "landing" / "pos"
    install_module("delta.tables", DeltaTable=_NoDelta)
    ns = {"spark": spark, "display": lambda df: df.show(), "notebookutils": fake_notebookutils(root)}

    # Lab 1 step 6 and Lab 3 step 1 (printed listings)
    run(chapter_file("lab-01-step-6.py"), ns, {'.format("delta")': '.format("parquet")'})
    run(chapter_file("lab-03-step-1.py"), ns, {'"Files/landing/pos"': repr(str(pos))})

    # Silver: harborline/lakehouse/nb_silver_pos.py (Lab 4 step 2 with the Lab 5 filter)
    run(PROJECT / "lakehouse/nb_silver_pos.py", ns,
        {f'"{ONELAKE}/hl_bronze.Lakehouse/Files/landing/pos"': repr(str(pos))})

    # Gold: harborline/lakehouse/nb_gold_daily_sales.py
    silver_path = wh / "sales.db" / "transactions"
    run(PROJECT / "lakehouse/nb_gold_daily_sales.py", ns, {
        f'"{ONELAKE}/hl_silver.Lakehouse/Tables/sales/transactions"': repr(str(silver_path)),
        f'"{ONELAKE}/hl_bronze.Lakehouse/Tables/dbo/stores"': repr(str(wh / "stores")),
        'format("delta")': 'format("parquet")',
        'spark.sql("OPTIMIZE daily_store_sales VORDER")': 'pass  # Fabric-only',
    })

    # Lab 8: materialized lake views over Tables shortcuts dbo.transactions and dbo.stores
    spark.sql("CREATE DATABASE IF NOT EXISTS dbo")
    spark.sql("CREATE OR REPLACE VIEW dbo.transactions AS SELECT * FROM sales.transactions")
    spark.sql("CREATE OR REPLACE VIEW dbo.stores AS SELECT * FROM stores")
    for stmt in source(PROJECT / "lakehouse/mlv_gold.sql").split(";"):
        stmt = "\n".join(l for l in stmt.split("\n") if not l.startswith("--")).strip()
        if not stmt:
            continue
        if stmt.startswith("CREATE SCHEMA"):
            spark.sql(stmt.replace("SCHEMA", "DATABASE"))
            continue
        m = re.match(r"CREATE MATERIALIZED LAKE VIEW IF NOT EXISTS (\S+)\s*"
                     r"(?:\(CONSTRAINT \w+ CHECK \((.*?)\) ON MISMATCH DROP\)\s*)?AS\s*(.*)", stmt, re.S)
        name, check, select = m.groups()
        if check:
            select = f"SELECT * FROM ({select}) WHERE {check}"
        spark.sql(f"CREATE TABLE {name} USING parquet AS {select}")
    return dict(ns=ns, wh=wh, pos=pos, root=root)


def test_lab1_stores(spark, lake):
    stores = spark.table("stores")
    assert stores.count() == 120
    # Lab 1 step 8 query (also valid Spark SQL)
    rows = spark.sql(source(chapter_file("lab-01-step-8.sql")).rstrip().rstrip(";")).collect()
    assert [(r.region, r.store_count) for r in rows] == [("East", 30), ("North", 30), ("South", 30), ("West", 30)]


def test_lab3_pos_files(spark, lake):
    pos = spark.read.parquet(str(lake["pos"]))
    assert pos.count() == 200_000
    assert pos.select("sale_date").distinct().count() == 14


def test_lab4_silver(spark, lake):
    silver = spark.table("sales.transactions")
    assert silver.count() == 200_000          # no duplicates or bad rows in the sample data
    assert "net_amount" in silver.columns


def test_lab4_gold_matches_silver(spark, lake):
    gold = spark.table("daily_store_sales")
    assert gold.count() == 120 * 14
    g = gold.selectExpr("ROUND(SUM(net_sales), 2)").first()[0]
    s = spark.table("sales.transactions").selectExpr("ROUND(SUM(net_amount), 2)").first()[0]
    assert g == s


def test_lab19_region_kept_in_gold(spark, lake):
    rows = spark.sql("SELECT region, COUNT(DISTINCT store_id) AS stores FROM daily_store_sales GROUP BY region").collect()
    assert sorted((r.region, r.stores) for r in rows) == [("East", 30), ("North", 30), ("South", 30), ("West", 30)]


def test_lab8_views(spark, lake):
    assert spark.table("mlv.daily_store_sales").count() == 120 * 14
    regions = spark.table("mlv.weekly_region_sales").select("region").distinct().count()
    assert regions == 4


def test_lab9_dq_check(lake, capsys):
    pytest.importorskip("duckdb")
    wh = lake["wh"]
    nu = fake_notebookutils(lake["root"])
    ns = {"notebookutils": nu}
    run(PROJECT / "lakehouse/nb_dq_gold_check.py", ns, {
        "delta_scan('/lakehouse/default/Tables/dbo/daily_store_sales')": f"read_parquet('{wh}/daily_store_sales/*.parquet')",
        "delta_scan('/lakehouse/default/Tables/mlv/daily_store_sales')": f"read_parquet('{wh}/mlv.db/daily_store_sales/*.parquet')",
    })
    assert "diff=0.00" in capsys.readouterr().out
    assert nu.notebook.exit_value == "OK"


def test_9_1_duckdb_and_polars(lake, tmp_path):
    pytest.importorskip("polars")
    pytest.importorskip("deltalake")
    wh = lake["wh"]
    ns = {}
    run(chapter_file("9.1-python-notebooks-without-spark.py"), ns, {
        "delta_scan('/lakehouse/default/Tables/dbo/daily_store_sales')": f"read_parquet('{wh}/daily_store_sales/*.parquet')",
        '"/lakehouse/default/Tables/dbo/top_stores_7d"': repr(str(tmp_path / "top_stores_7d")),
    })
    assert ns["top_stores"].height == 5
    assert (tmp_path / "top_stores_7d" / "_delta_log").is_dir()


def test_lab11_orders_by_region(spark, lake):
    import pandas as pd
    orders = pd.DataFrame({"order_id": range(1, 2001)})
    orders["store_id"] = orders.order_id % 120 + 1
    orders["amount"] = 5 + (orders.order_id % 40) * 1.25
    spark.createDataFrame(orders).write.mode("overwrite").saveAsTable("app_orders")
    ns = {"spark": spark}
    run(chapter_file("lab-11-step-6.py"), ns)  # prints four regions
    total = spark.sql("SELECT COUNT(*) FROM app_orders o JOIN stores s ON s.store_id = o.store_id").first()[0]
    assert total == 2000


def test_lab16_forecast(spark, lake, tmp_path, monkeypatch):
    mlflow = pytest.importorskip("mlflow")
    pytest.importorskip("sklearn")
    monkeypatch.chdir(tmp_path)
    monkeypatch.setenv("MLFLOW_ALLOW_FILE_STORE", "true")
    mlflow.set_tracking_uri(f"file:{tmp_path / 'mlruns'}")

    class MLFlowTransformer:  # stands in for synapse.ml.predict.MLFlowTransformer
        def __init__(self, inputCols, outputCol, modelName, modelVersion):
            self.cols, self.out = inputCols, outputCol
            self.model = mlflow.pyfunc.load_model(f"models:/{modelName}/{modelVersion}")

        def transform(self, df):
            pdf = df.toPandas()
            # Spark's toPandas() can widen int columns; PREDICT passes Spark's int (int32) types
            pdf[self.out] = self.model.predict(pdf[self.cols].astype("int32"))
            return spark.createDataFrame(pdf)

    install_module("synapse.ml.predict", MLFlowTransformer=MLFlowTransformer)
    ns = {"spark": spark, "display": lambda df: df.show(), "mlflow": mlflow}
    run(PROJECT / "ml/nb_forecast_train.py", ns)
    assert len(ns["train"]) == 120 * 11 and len(ns["test"]) == 120 * 3
    assert spark.table("store_sales_forecast").count() == 120
