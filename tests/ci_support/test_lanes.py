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


def test_table_has_one_lane_per_shard_and_the_three_other_lanes():
    table = lanes.load_lanes()
    count = table["shards"]
    assert isinstance(count, int) and count >= 1
    shard_names = [f"shard-{i}" for i in range(count)]
    assert lanes.lane_names() == [
        *shard_names,
        "swarm-imm",
        "swarm-inv",
        "lint-serial",
    ]
    artifacts = [lane["artifact"] for lane in table["lanes"]]
    assert artifacts == [
        *[f"ci-record-shard-{i}" for i in range(count)],
        "ci-record-swarm-imm",
        "ci-record-swarm-inv",
        "ci-record-lint-serial",
    ]
    assert len(set(artifacts)) == count + 3
    assert lanes.marker_expression("swarm-imm") == "imm"
    assert lanes.marker_expression("swarm-inv") == "inv"
    assert lanes.marker_expression("shard-0") is None
    assert lanes.marker_expression("lint-serial") is None


def test_every_shard_lane_carries_the_group_big_and_its_index():
    table = lanes.load_lanes()
    shard_lanes = [lane for lane in table["lanes"] if lane["name"].startswith("shard-")]
    assert len(shard_lanes) == table["shards"]
    for index, lane in enumerate(shard_lanes):
        assert lane["group"] == "big"
        assert lane["selection"] == {"sharded": True, "shard": index}
    assert all(
        "group" not in lane for lane in table["lanes"] if lane not in shard_lanes
    )


def test_expected_artifacts_for_each_event():
    count = lanes.load_lanes()["shards"]
    for event in ("push", "pull_request", "workflow_dispatch"):
        names = lanes.expected_artifacts(event)
        assert len(names) == count + 3
        assert len(set(names)) == count + 3
    assert lanes.expected_artifacts("schedule") == []


def _template(artifact: str = "ci-record-shard-{index}") -> dict:
    return {
        "name": "shard",
        "artifact": artifact,
        "group": "big",
        **{**BASE_LANE, "selection": {"sharded": True}},
    }


def _write_template(tmp_path: Path, shards, lane: dict) -> Path:
    path = tmp_path / "lanes.yaml"
    path.write_text(
        yaml.safe_dump({"exclusions": [], "shards": shards, "lanes": [lane]}),
        encoding="utf-8",
    )
    return path


def test_template_expands_to_one_lane_per_shard(tmp_path):
    table = lanes.load_lanes(_write_template(tmp_path, 3, _template()))
    assert [lane["name"] for lane in table["lanes"]] == [
        "shard-0",
        "shard-1",
        "shard-2",
    ]
    assert [lane["artifact"] for lane in table["lanes"]] == [
        "ci-record-shard-0",
        "ci-record-shard-1",
        "ci-record-shard-2",
    ]
    assert [lane["selection"]["shard"] for lane in table["lanes"]] == [0, 1, 2]
    assert all(lane["trigger"] == "per-push" for lane in table["lanes"])
    assert all(lane["runs_on_event"] == ["push"] for lane in table["lanes"])
    assert all(lane["group"] == "big" for lane in table["lanes"])


def test_a_changed_shard_count_changes_the_number_of_lanes(tmp_path):
    for count in (1, 2, 5):
        path = _write_template(tmp_path, count, _template())
        assert lanes.lane_names(path) == [f"shard-{i}" for i in range(count)]
        assert len(lanes.expected_artifacts("push", path)) == count


@pytest.mark.parametrize("shards", [None, 0, -1, "3", 2.5, True])
def test_template_with_no_usable_shard_count_is_rejected(tmp_path, shards):
    path = _write_template(tmp_path, shards, _template())
    with pytest.raises(ValueError, match="lanes.yaml.*`shards` must be an integer"):
        lanes.load_lanes(path)


def test_template_artifact_without_the_index_token_is_rejected(tmp_path):
    path = _write_template(tmp_path, 2, _template("ci-record-shard"))
    with pytest.raises(ValueError, match="must contain {index}"):
        lanes.load_lanes(path)


def test_the_checks_still_apply_to_expanded_lanes(tmp_path):
    clash = _lane("shard-1", "ci-record-other")
    path = tmp_path / "lanes.yaml"
    path.write_text(
        yaml.safe_dump({"exclusions": [], "shards": 3, "lanes": [_template(), clash]}),
        encoding="utf-8",
    )
    with pytest.raises(ValueError, match="two lanes are named 'shard-1'"):
        lanes.load_lanes(path)
    path.write_text(
        yaml.safe_dump(
            {
                "exclusions": [],
                "shards": 3,
                "lanes": [_template(), _lane("other", "ci-record-shard-2")],
            }
        ),
        encoding="utf-8",
    )
    with pytest.raises(ValueError, match="share the artifact name"):
        lanes.load_lanes(path)
    bad = {**_template(), "trigger": "sometimes"}
    with pytest.raises(ValueError, match="unknown trigger"):
        lanes.load_lanes(_write_template(tmp_path, 2, bad))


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
