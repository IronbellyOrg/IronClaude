"""The captured fixtures of this folder join to each other and load."""

import json
from pathlib import Path

import pytest

FIXTURES = Path(__file__).parent / "fixtures"


def load(name: str) -> dict:
    return json.loads((FIXTURES / f"captured-{name}.json").read_text(encoding="utf-8"))


@pytest.mark.parametrize("n", range(1, 6))
def test_a_tab_map_entry_matches_the_dispatch_of_its_worker(n):
    tab = load(f"tab-map-{n}")
    dispatch = load(f"worker-show-{n}")["result"]["dispatch"]

    assert tab["file_name"] == dispatch["assigneePaneKey"].replace(":", "+")
    assert tab["lines"][2] == dispatch["assigneeHandle"]


@pytest.mark.parametrize("name", ["worktree-current", "worktree-list"])
def test_a_kept_worktree_capture_loads(name):
    assert load(name)["ok"] is True
