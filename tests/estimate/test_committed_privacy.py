"""The committed estimation files name no non-public repository (the repository is public)."""

from __future__ import annotations

import json
from pathlib import Path

import pytest

from superclaude.cli.estimate import acquire, visibility

DATASET = Path(__file__).resolve().parents[2] / ".dev" / "estimation" / "dataset"
COMMITTED = [
    p
    for name in ("survey.json", "manifest.json", "acquire-summary.json")
    for p in sorted(DATASET.glob(f"*/{name}"))
]


def row(repo, vis, files, items):
    return {"repository": repo, "visibility": vis, "files": files, "items": items}


def test_aggregate_non_public_folds_the_non_public_rows_into_one_unnamed_row():
    rows = [
        row("o/pub", "public", {"a": 1}, {"x": 2}),
        row("o/one", "non_public", {"a": 2, "b": 1}, {"x": 3}),
        row("o/two", "non_public", {"a": 5}, {"x": 1, "y": 4}),
    ]
    out = acquire.aggregate_non_public(rows)
    assert [r["repository"] for r in out] == ["o/pub", visibility.NON_PUBLIC_AGGREGATE]
    assert out[1]["files"] == {"a": 7, "b": 1} and out[1]["items"] == {"x": 4, "y": 4}
    assert "o/one" not in json.dumps(out) and "o/two" not in json.dumps(out)


def test_aggregate_non_public_leaves_public_rows_alone():
    rows = [row("o/pub", "public", {"a": 1}, {"x": 2})]
    assert acquire.aggregate_non_public(rows) == rows


@pytest.mark.skipif(not COMMITTED, reason="no committed snapshot files")
@pytest.mark.parametrize("path", COMMITTED, ids=lambda p: f"{p.parent.name}/{p.name}")
def test_a_committed_file_holds_no_non_public_row_but_the_aggregate(path):
    doc = json.loads(path.read_text(encoding="utf-8"))
    for r in doc.get("repositories", []):
        if r.get("visibility") != visibility.PUBLIC:
            assert r["repository"] == visibility.NON_PUBLIC_AGGREGATE, path
    assert not [
        k
        for k in doc.get("source_hashes", {})
        if k.startswith("raw/")
        and not any(
            k == f"raw/{r['repository']}"
            for r in doc["repositories"]
            if r.get("visibility") == visibility.PUBLIC
        )
    ], path
