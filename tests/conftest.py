"""Shared helpers for running the book's listings on a local machine.

Fabric notebooks run on Fabric's Spark, Delta Lake and OneLake. Locally we run the same code
on open-source Spark with Parquet tables, DuckDB and Polars, after a few text substitutions:
OneLake paths become local folders, and Fabric-only calls are replaced with small fakes.
Each test says what it substitutes.
"""
import os
import pathlib
import sys
import types

import pytest

ROOT = pathlib.Path(__file__).resolve().parents[1]
CHAPTERS = ROOT / "chapters"
PROJECT = ROOT / "harborline"
ONELAKE = "abfss://Harborline-Dev@onelake.dfs.fabric.microsoft.com"


def chapter_file(name):
    """Find a listing in chapters/ by its file name, for example 'lab-01-step-6.py'."""
    hits = list(CHAPTERS.glob(f"*/{name}"))
    assert len(hits) == 1, f"{name}: {hits}"
    return hits[0]


def source(path, subs=None, cells=None):
    """Read a listing or project notebook, drop notebook magics, apply substitutions.

    cells: for a project notebook marked with '# %%', keep only cells whose title contains
    one of these strings.
    """
    text = pathlib.Path(path).read_text(encoding="utf8")
    if cells is not None:
        parts = text.split("# %% ")[1:]
        text = "\n".join(p.split("\n", 1)[1] for p in parts if any(c in p.split("\n", 1)[0] for c in cells))
    text = "\n".join(l for l in text.split("\n") if not l.lstrip().startswith("%"))
    for old, new in (subs or {}).items():
        assert old in text, f"substitution target not found in {path}: {old!r}"
        text = text.replace(old, new)
    return text


def run(path, namespace, subs=None, cells=None):
    code = source(path, subs, cells)
    exec(compile(code, str(path), "exec"), namespace)
    return namespace


class FakeFS:
    """Stands in for notebookutils.fs: writes OneLake paths into a local folder."""

    def __init__(self, root):
        self.root = pathlib.Path(root)

    def local(self, path):
        p = pathlib.Path(path.replace(ONELAKE + "/", "").replace("file:", ""))
        return p if p.is_absolute() else self.root / p

    def put(self, path, content, overwrite=False):
        p = self.local(path)
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(content, encoding="utf8")

    def cp(self, src, dst, recurse=False):
        s, d = pathlib.Path(src.replace("file:", "")), self.local(dst)
        d.parent.mkdir(parents=True, exist_ok=True)
        d.write_bytes(s.read_bytes())


class FakeNotebook:
    def __init__(self):
        self.exit_value = None

    def exit(self, value):
        self.exit_value = value


def fake_notebookutils(root):
    nu = types.SimpleNamespace(fs=FakeFS(root), notebook=FakeNotebook())
    return nu


@pytest.fixture
def notebookutils(tmp_path):
    return fake_notebookutils(tmp_path / "onelake")


def install_module(name, **attrs):
    """Put a fake module (and its parents) into sys.modules."""
    parts = name.split(".")
    for i in range(1, len(parts) + 1):
        mod_name = ".".join(parts[:i])
        if mod_name not in sys.modules:
            sys.modules[mod_name] = types.ModuleType(mod_name)
        if i > 1:
            setattr(sys.modules[".".join(parts[:i - 1])], parts[i - 1], sys.modules[mod_name])
    for k, v in attrs.items():
        setattr(sys.modules[name], k, v)
    return sys.modules[name]


@pytest.fixture(scope="session")
def spark(tmp_path_factory):
    pyspark = pytest.importorskip("pyspark")
    from pyspark.sql import SparkSession

    wh = tmp_path_factory.mktemp("warehouse")
    os.environ.setdefault("PYSPARK_PYTHON", sys.executable)
    s = (SparkSession.builder.master("local[2]")
         .appName("harborline-tests")
         .config("spark.ui.enabled", "false")
         .config("spark.sql.shuffle.partitions", "4")
         .config("spark.sql.warehouse.dir", str(wh))
         .config("spark.sql.session.timeZone", "UTC")
         .getOrCreate())
    s.sparkContext.setLogLevel("ERROR")
    s._harborline_wh = wh
    yield s
    s.stop()
