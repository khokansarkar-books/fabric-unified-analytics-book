"""Every listing in chapters/ and every file in harborline/ must at least parse.

Python, JSON and Terraform are parsed fully. SQL is parsed with sqlglot in the Spark or T-SQL
dialect. A few statements use Fabric-only syntax that no open-source parser knows; those are
matched by the patterns in FABRIC_ONLY and were checked against Microsoft's documentation instead.
KQL, DAX, TMDL, Power Query M and GQL have no open-source parser and are not checked here.
"""
import ast
import json
import re

import pytest

from conftest import CHAPTERS, PROJECT

sqlglot = pytest.importorskip("sqlglot")

FILES = sorted(p for d in (CHAPTERS, PROJECT) for p in d.rglob("*") if p.is_file() and p.name != "README.md")

T_SQL_HINTS = ("10-fabric-data-warehouse", "11-fabric-databases", "warehouse", "sqldb", "checks.sql",
               "lab-01-step-8", "4.1-inside", "lab-04-step-6", "19.2-onelake", "lab-19-step-5")
STREAM_SQL = ("12.2-eventstreams", "es_freezers_avg5m")

# Fabric-only statements: (pattern, where it is documented)
FABRIC_ONLY = [
    (r"^\s*CREATE MATERIALIZED LAKE VIEW", "Materialized lake views, Spark SQL reference"),
    (r"^\s*OPTIMIZE \S+ VORDER", "Delta table maintenance in Fabric (V-Order)"),
    (r"^\s*VACUUM \S+ RETAIN", "Delta VACUUM"),
    (r"^\s*RESTORE TABLE", "Delta RESTORE"),
    (r"AS CLONE OF", "Warehouse table clones"),
    (r"OPTION \(FOR TIMESTAMP AS OF", "Warehouse time travel"),
    (r"OPENROWSET\(\s*BULK", "Warehouse OPENROWSET"),
]


def sql_statements(text):
    text = "\n".join(l for l in text.split("\n") if not l.startswith("%%"))
    for batch in re.split(r"^GO\s*$", text, flags=re.M):
        # split on semicolons at line ends, keeping procedure and function bodies whole
        if re.search(r"CREATE (PROCEDURE|FUNCTION)", batch):
            yield batch
            continue
        for stmt in re.split(r";\s*\n", batch):
            if stmt.strip() and not all(l.strip().startswith("--") or not l.strip() for l in stmt.split("\n")):
                yield stmt


@pytest.mark.parametrize("path", [p for p in FILES if p.suffix == ".py"], ids=lambda p: p.name)
def test_python_parses(path):
    text = "\n".join(l for l in path.read_text().split("\n") if not l.lstrip().startswith("%"))
    ast.parse(text)


@pytest.mark.parametrize("path", [p for p in FILES if p.suffix == ".json"], ids=lambda p: p.name)
def test_json_parses(path):
    json.loads(path.read_text())


@pytest.mark.parametrize("path", [p for p in FILES if p.suffix == ".tf"], ids=lambda p: p.name)
def test_terraform_parses(path):
    hcl2 = pytest.importorskip("hcl2")
    hcl2.loads(path.read_text())


@pytest.mark.parametrize("path", [p for p in FILES if p.suffix == ".sql"], ids=lambda p: p.name)
def test_sql_parses(path):
    s = str(path)
    if any(h in s for h in STREAM_SQL):
        pytest.skip("Eventstream SQL (Stream Analytics dialect) has no open-source parser")
    dialect = "tsql" if any(h in s for h in T_SQL_HINTS) else "spark"
    for stmt in sql_statements(path.read_text()):
        if any(re.search(p, stmt, re.M) for p, _ in FABRIC_ONLY):
            continue
        parsed = sqlglot.parse(stmt, read=dialect, error_level=sqlglot.ErrorLevel.RAISE)
        kinds = [type(x).__name__ for x in parsed if x is not None]
        assert "Command" not in kinds, f"{path.name}: not understood as SQL:\n{stmt}"


def test_every_listing_is_indexed():
    index = (CHAPTERS / "README.md").read_text()
    listed = set(re.findall(r"\(([^)]+)\)", index))
    files = {f"{p.parent.name}/{p.name}" for p in CHAPTERS.rglob("*") if p.is_file() and p.name != "README.md"}
    assert files <= listed, sorted(files - listed)
