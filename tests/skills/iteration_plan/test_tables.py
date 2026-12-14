"""tables.py: the only TSV reader and writer, driven by data/tsv-schemas.json."""

import sys
from pathlib import Path

import pytest

SKILL = (
    Path(__file__).resolve().parents[3]
    / "src"
    / "superclaude"
    / "skills"
    / "sc-iteration-plan-protocol"
)
sys.path.insert(0, str(SKILL / "scripts"))
from lib import tables  # noqa: E402

RULING = {
    "id": "R1",
    "time": "2026-12-12T05:00:00Z",
    "kind": "include",
    "key": "WEB-1",
    "before": "",
    "value": "",
    "reason": "owner said so",
    "source": "chat",
    "by": "kim",
    "supersedes": "",
}


def test_round_trip_and_unchanged_write_touches_nothing(tmp_path):
    p = tmp_path / "rulings.tsv"
    assert tables.write(p, [RULING]) is True
    assert (
        p.read_text().splitlines()[0].split("\t")
        == tables.schema("rulings.tsv")["columns"]
    )
    assert tables.read(p) == [RULING]
    before = p.stat().st_mtime_ns
    assert tables.write(p, [RULING]) is False and p.stat().st_mtime_ns == before


def test_a_value_outside_a_closed_list_is_rejected(tmp_path):
    with pytest.raises(tables.TablesError, match="not one of"):
        tables.write(tmp_path / "rulings.tsv", [{**RULING, "kind": "nonsense"}])
    assert not (tmp_path / "rulings.tsv").exists()
    tables.write(
        tmp_path / "rulings.tsv", [{**RULING, "kind": "move"}]
    )  # beside the passing case


def test_a_file_whose_header_differs_is_rejected(tmp_path):
    p = tmp_path / "keys.tsv"
    p.write_text("key\trepo\n" + "WEB-1\tx\n")
    with pytest.raises(tables.TablesError, match="header differs"):
        tables.read(p)
    p.write_text("")
    with pytest.raises(tables.TablesError, match="empty"):
        tables.read(p)


def test_wrong_column_count_unknown_column_missing_column_and_tabs(tmp_path):
    cols = tables.schema("keys.tsv")["columns"]
    p = tmp_path / "keys.tsv"
    p.write_text("\t".join(cols) + "\nWEB-1\tonly-two\n")
    with pytest.raises(tables.TablesError, match="columns, expected"):
        tables.read(p)
    good = {c: "" for c in cols} | {"state": "open"}
    with pytest.raises(tables.TablesError, match="unknown column"):
        tables.check_row("keys.tsv", {**good, "extra": "x"})
    with pytest.raises(tables.TablesError, match="is missing"):
        tables.check_row("keys.tsv", {k: v for k, v in good.items() if k != "title"})
    with pytest.raises(tables.TablesError, match="tab or a line break"):
        tables.check_row("keys.tsv", {**good, "title": "a\tb"})
    with pytest.raises(tables.TablesError, match="no schema"):
        tables.schema("nope.tsv")


def test_append_creates_the_header_and_refuses_a_bad_file(tmp_path):
    p = tmp_path / "rulings.tsv"
    tables.append(p, RULING)
    tables.append(p, {**RULING, "id": "R2"})
    assert [r["id"] for r in tables.read(p)] == ["R1", "R2"]
    p.write_text("garbage\n")
    with pytest.raises(tables.TablesError):
        tables.append(p, RULING)


def test_schema_lookup_by_run_relative_path():
    assert tables.schema("plan/selection.tsv") is tables.schema("selection.tsv")
    assert tables.schema("apply-plan.tsv")["columns"][0] == "action id"
