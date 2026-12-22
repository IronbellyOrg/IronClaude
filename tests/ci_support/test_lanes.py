"""The lane table loader (``tests/ci_support/lanes.py``) and its exclusion source (issue 1420)."""

from __future__ import annotations

import warnings
from pathlib import Path

import pytest
import yaml

from tests.ci_support import lanes

BASE_LANE = {
    "trigger": "per-push",
    "runs_on_event": ["push"],
    "selection": {"paths": ["tests"]},
    "approved_assignment": [],
}


def _write(tmp_path: Path, exclusions: list, lane_list: list) -> Path:
    path = tmp_path / "lanes.yaml"
    path.write_text(
        yaml.safe_dump({"exclusions": exclusions, "shards": None, "lanes": lane_list}),
        encoding="utf-8",
    )
    return path


def _lane(name: str, artifact: str) -> dict:
    return {"name": name, "artifact": artifact, **BASE_LANE}


def test_loader_returns_both_exclusion_kinds():
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        assert lanes.exclusions("ignore-everywhere") == [
            "tests/sprint/test_property_based.py"
        ]
        assert lanes.exclusions("serial-only") == [
            "tests/cli/test_verify_sync_hooks.py"
        ]


def test_table_has_the_four_lanes_with_distinct_artifacts():
    table = lanes.load_lanes()
    assert lanes.lane_names() == ["big", "swarm-imm", "swarm-inv", "lint-serial"]
    artifacts = [lane["artifact"] for lane in table["lanes"]]
    assert artifacts == [
        "ci-record-big",
        "ci-record-swarm-imm",
        "ci-record-swarm-inv",
        "ci-record-lint-serial",
    ]
    assert len(set(artifacts)) == 4
    assert lanes.marker_expression("swarm-imm") == "imm"
    assert lanes.marker_expression("swarm-inv") == "inv"
    assert lanes.marker_expression("big") is None
    assert lanes.marker_expression("lint-serial") is None


def test_expected_artifacts_for_each_event():
    for event in ("push", "pull_request", "workflow_dispatch"):
        assert len(lanes.expected_artifacts(event)) == 4
    assert lanes.expected_artifacts("schedule") == []


def test_missing_exclusion_path_warns_and_does_not_fail(tmp_path):
    path = _write(
        tmp_path,
        [{"path": "tests/no_such_folder/test_nothing.py", "kind": "ignore-everywhere"}],
        [_lane("big", "ci-record-big")],
    )
    with pytest.warns(UserWarning, match="does not exist"):
        table = lanes.load_lanes(path)
    assert table["exclusions"][0]["path"] == "tests/no_such_folder/test_nothing.py"


def test_unknown_exclusion_kind_is_rejected(tmp_path):
    path = _write(
        tmp_path,
        [{"path": "tests/conftest.py", "kind": "sometimes"}],
        [_lane("big", "ci-record-big")],
    )
    with pytest.raises(ValueError, match="unknown exclusion kind"):
        lanes.load_lanes(path)
    with pytest.raises(ValueError, match="unknown exclusion kind"):
        lanes.exclusions("sometimes")


def test_two_lanes_sharing_an_artifact_name_are_rejected(tmp_path):
    path = _write(tmp_path, [], [_lane("a", "ci-record-x"), _lane("b", "ci-record-x")])
    with pytest.raises(ValueError, match="share the artifact name"):
        lanes.load_lanes(path)


def test_two_lanes_with_one_name_are_rejected(tmp_path):
    path = _write(tmp_path, [], [_lane("a", "ci-record-a"), _lane("a", "ci-record-b")])
    with pytest.raises(ValueError, match="two lanes are named"):
        lanes.load_lanes(path)


def test_fingerprint_is_stable_and_follows_the_bytes(tmp_path):
    assert lanes.fingerprint() == lanes.fingerprint()
    path = _write(tmp_path, [], [_lane("a", "ci-record-a")])
    first = lanes.fingerprint(path)
    path.write_text(path.read_text(encoding="utf-8") + "# changed\n", encoding="utf-8")
    assert lanes.fingerprint(path) != first


def test_collect_ignore_is_built_from_the_exclusion_source():
    """Task 2: tests/conftest.py keeps its present list, now derived from lanes.yaml (N-13)."""
    from tests import conftest

    assert conftest.collect_ignore == ["sprint/test_property_based.py"]
