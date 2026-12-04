"""The committed estimation files name no non-public repository (the repository is public)."""

from __future__ import annotations

import json
from pathlib import Path

from superclaude.cli.estimate import acquire, visibility

DATASET = Path(__file__).resolve().parents[2] / ".dev" / "estimation" / "dataset"
# Actual historical privacy checks live in acceptance/estimate/.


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
