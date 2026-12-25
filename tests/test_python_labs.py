"""Python listings that need no Spark: Labs 6, 7, 9 (pricing function) and 12, plus 11's sample data.

Fabric services are replaced with small fakes: notebookutils writes to a local folder,
fabric.functions provides the decorator, and azure.eventhub collects events in memory.
The numbers checked are the ones the book prints.
"""
import json
import pathlib
import re

import pytest

from conftest import PROJECT, chapter_file, fake_notebookutils, install_module, run, source


def test_lab6_supplier_prices(tmp_path):
    pd = pytest.importorskip("pandas")
    nu = fake_notebookutils(tmp_path)
    run(chapter_file("lab-06-step-1.py"), {"notebookutils": nu})
    csv = tmp_path / "hl_bronze.Lakehouse/Files/reference/supplier_prices.csv"
    df = pd.read_csv(csv)
    assert len(df) == 5000
    # The dataflow (section 6.1) keeps unit_cost > 0 and trims supplier: 4,949 rows remain
    clean = df[(df.unit_cost > 0) & df.product_id.notna()].assign(supplier=lambda d: d.supplier.str.strip())
    assert len(clean) == 4949
    assert (df.supplier != df.supplier.str.strip()).any() and (clean.supplier == clean.supplier.str.strip()).all()


def test_lab7_open_mirroring(tmp_path):
    pd = pytest.importorskip("pandas")
    pytest.importorskip("pyarrow")
    nu = fake_notebookutils(tmp_path)
    landing = tmp_path / "LandingZone"
    ns = {"notebookutils": nu}
    run(PROJECT / "mirroring/nb_open_mirroring_loyalty.py", ns,
        {'"<paste your landing zone URL here>"': repr(str(landing))})
    table = landing / "orders"
    assert json.loads((table / "_metadata.json").read_text()) == {"keyColumns": ["order_id"]}
    files = sorted(table.glob("*.parquet"))
    assert [f.name for f in files] == [f"{1:020d}.parquet", f"{2:020d}.parquet"]
    # Apply the row markers the way the mirroring engine does: 0 insert, 1 update, 2 delete, by key
    state = {}
    for f in files:
        for r in pd.read_parquet(f).to_dict("records"):
            if r["__rowMarker__"] == 2:
                state.pop(r["order_id"], None)
            else:
                state[r["order_id"]] = r
    status = pd.Series([r["status"] for r in state.values()]).value_counts().to_dict()
    assert status == {"placed": 985, "collected": 10}     # Lab 7 step 6


def test_lab9_pricing_function():
    class UserDataFunctions:
        def function(self):
            return lambda f: f

    install_module("fabric.functions", UserDataFunctions=UserDataFunctions)
    ns = {}
    run(PROJECT / "functions/hl_pricing/function_app.py", ns)
    assert ns["suggested_price"](2.10, 35) == 3.23
    with pytest.raises(ValueError):
        ns["suggested_price"](2.10, 100)


class _Batch(list):
    def __init__(self, limit=1000):
        super().__init__()
        self.limit = limit

    def add(self, event):
        if len(self) >= self.limit:
            raise ValueError("EventDataBatch has reached its size limit")
        self.append(event)


class _Producer:
    sent = []

    @classmethod
    def from_connection_string(cls, conn):
        assert conn == "<paste the connection string here>"
        cls.sent = []
        return cls()

    def create_batch(self):
        return _Batch()

    def send_batch(self, batch):
        type(self).sent.extend(batch)

    def close(self):
        pass


def test_lab12_13_freezer_simulator(capsys):
    install_module("azure.eventhub", EventData=lambda body: body, EventHubProducerClient=_Producer)
    run(PROJECT / "realtime/nb_freezer_simulator.py", {})
    assert "sent 4800 readings" in capsys.readouterr().out
    events = [json.loads(e) for e in _Producer.sent]
    assert len(events) == 4800
    assert {e["freezer_key"] for e in events} >= {"37-1", "120-2"}
    warm = max(e["temp_c"] for e in events if e["store_id"] == 37 and e["freezer_id"] == 1)
    others = max(e["temp_c"] for e in events if (e["store_id"], e["freezer_id"]) != (37, 1))
    assert warm > -15 > others            # only freezer 37-1 breaches


def test_lab12_printed_simulator_runs(capsys):
    install_module("azure.eventhub", EventData=lambda body: body, EventHubProducerClient=_Producer)
    run(chapter_file("lab-12-step-5-2.py"), {})
    assert "sent 4800 readings" in capsys.readouterr().out


def test_lab11_sample_data_counts():
    """Lab 11 step 3 and 4 rebuilt in DuckDB: 250 members, 2,000 orders, 1,990 placed and 10 collected."""
    duckdb = pytest.importorskip("duckdb")
    con = duckdb.connect()
    con.sql("CREATE TABLE members (member_id INT PRIMARY KEY, name VARCHAR, home_store_id INT, joined_on DATE)")
    con.sql("CREATE TABLE orders (order_id INT PRIMARY KEY, member_id INT REFERENCES members(member_id), "
            "store_id INT, status VARCHAR DEFAULT 'placed', amount DECIMAL(10,2), placed_at TIMESTAMP)")
    # TOP (2000) over sys.all_objects squared gives numbers 1..2000
    con.sql("INSERT INTO members SELECT i, 'Member ' || i, (i % 120) + 1, DATE '2026-12-01' - i::INT "
            "FROM range(1, 2001) t(i) WHERE i <= 250")
    con.sql("INSERT INTO orders (order_id, member_id, store_id, amount, placed_at) "
            "SELECT i, (i % 250) + 1, (i % 120) + 1, 5 + (i % 40) * 1.25, now() FROM range(1, 2001) t(i)")
    con.sql("UPDATE orders SET status = 'collected' WHERE order_id BETWEEN 1 AND 10")
    rows = dict(con.sql("SELECT status, COUNT(*) FROM orders GROUP BY status").fetchall())
    assert rows == {"placed": 1990, "collected": 10}
    assert con.sql("SELECT COUNT(*) FROM members").fetchall()[0][0] == 250


def test_lab11_vector_search_order():
    """The printed vectors: products nearest to whole milk by cosine distance."""
    text = source(chapter_file("lab-11-step-7.sql"))
    rows = re.findall(r"\((\d+), '([^']+)',\s*'\[([^\]]+)\]'\)", text)
    vec = {int(i): (name, [float(x) for x in v.split(",")]) for i, name, v in rows}

    def cos_dist(a, b):
        dot = sum(x * y for x, y in zip(a, b))
        na, nb = sum(x * x for x in a) ** 0.5, sum(y * y for y in b) ** 0.5
        return 1 - dot / (na * nb)

    q = vec[1][1]
    ranked = sorted((cos_dist(v, q), name) for pid, (name, v) in vec.items() if pid != 1)[:3]
    assert [n for _, n in ranked] == ["Semi-skimmed milk 1L", "Oat drink 1L", "Butter 250g"]
