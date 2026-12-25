"""The Lab 4 merge pattern on a real Delta table, with delta-rs.

Lab 4 step 3 says that running the silver notebook twice leaves the row count unchanged,
because MERGE on txn_id updates rows that exist and inserts the rest. Fabric runs this with
Spark's DeltaTable API; here the same merge (whenMatchedUpdateAll, whenNotMatchedInsertAll)
runs with the deltalake package on a sample of the Lab 3 data.
"""
import pytest

deltalake = pytest.importorskip("deltalake")
pd = pytest.importorskip("pandas")
pa = pytest.importorskip("pyarrow")


def incoming(n=5000, price_bump=0.0):
    i = pd.RangeIndex(n)
    df = pd.DataFrame({
        "txn_id": i.astype("int64"),
        "store_id": (i % 120 + 1).astype("int32"),
        "quantity": (i % 4 + 1).astype("int32"),
        "unit_price": (0.5 + (i % 200) / 10 + price_bump).round(2),
    })
    df["net_amount"] = (df.quantity * df.unit_price).round(2)
    return pa.Table.from_pandas(df, preserve_index=False)


def merge(path, source):
    (deltalake.DeltaTable(path)
        .merge(source, "t.txn_id = s.txn_id", source_alias="s", target_alias="t")
        .when_matched_update_all()
        .when_not_matched_insert_all()
        .execute())


def test_merge_is_idempotent(tmp_path):
    path = str(tmp_path / "transactions")
    deltalake.write_deltalake(path, incoming())            # first load: saveAsTable branch
    merge(path, incoming())                                 # second run: merge branch
    merge(path, incoming())
    t = deltalake.DeltaTable(path).to_pandas()
    assert len(t) == 5000 and t.txn_id.is_unique


def test_merge_applies_corrections(tmp_path):
    path = str(tmp_path / "transactions")
    deltalake.write_deltalake(path, incoming())
    merge(path, incoming(n=6000, price_bump=1.0))           # a resent day with fixed prices and new rows
    t = deltalake.DeltaTable(path).to_pandas().set_index("txn_id").sort_index()
    assert len(t) == 6000
    assert t.loc[0, "unit_price"] == pytest.approx(1.5)
    assert deltalake.DeltaTable(path).version() == 1
