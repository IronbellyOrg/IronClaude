"""``scripts/ci_selection.py check`` (issue 1420, Task 10): every dry run named by the plan."""

from __future__ import annotations

import copy
import json
import warnings
from pathlib import Path

import pytest

from tests.ci_support import lanes

SERIAL = "tests/cli/test_verify_sync_hooks.py"
FILES = ["tests/a/test_a.py", "tests/b/test_b.py", "tests/swarm/test_s.py"]
IDS = {
    "tests/a/test_a.py": ["tests/a/test_a.py::test_a1", "tests/a/test_a.py::test_a2"],
    "tests/b/test_b.py": ["tests/b/test_b.py::test_b1"],
    "tests/swarm/test_s.py": [
        "tests/swarm/test_s.py::test_s_imm",
        "tests/swarm/test_s.py::test_s_inv",
        "tests/swarm/test_s.py::test_s_plain",
    ],
    SERIAL: [f"{SERIAL}::test_v1", f"{SERIAL}::test_v2"],
}
NA = "not applicable (keep)"
KEEP_IMM = {
    "node_ids": ["tests/swarm/test_s.py::test_s_imm"],
    "action": "keep",
    "destination": ["big", "swarm-imm"],
    "keep_reason_and_end": "both lanes collect it today",
    "protection_lost": NA,
    "why_roi_too_low": NA,
    "revert_path": NA,
    "approver": "pending: reviewer of this pull request",
}
DROP_A2 = {
    "node_ids": ["tests/a/test_a.py::test_a2"],
    "action": "drop",
    "time_saved": {
        "measured_worker_seconds": 4.0,
        "run_links": ["https://example.invalid/run/9"],
    },
    "protection_lost": "none",
    "why_roi_too_low": "tiny",
    "still_covered_by": ["tests/a/test_a.py::test_a1"],
    "revert_path": "revert the pull request",
    "approver": "owner: a name, 2026-12-23",
}


BIG_LANE = {
    "name": "big",
    "trigger": "per-push",
    "runs_on_event": ["push", "pull_request", "workflow_dispatch"],
    "selection": {"paths": ["tests"]},
    "artifact": "ci-record-big",
    "approved_assignment": [],
}


def with_shard_lanes(table, shards):
    """``table`` with its lanes ``big`` or ``shard-<i>`` replaced by ``shards`` shard lanes (``shards`` set)."""
    shard_lanes = [
        {
            **BIG_LANE,
            "name": f"shard-{index}",
            "selection": {"sharded": True, "shard": index},
            "artifact": f"ci-record-shard-{index}",
            "group": "big",
        }
        for index in range(shards)
    ]
    others = [
        lane
        for lane in table["lanes"]
        if lane["name"] != "big" and not lane["name"].startswith("shard-")
    ]
    return {**table, "shards": shards, "lanes": [*shard_lanes, *others]}


@pytest.fixture(scope="module")
def table():
    """The real lane table with its shard lanes replaced by the former path lane ``big`` and ``shards`` null,
    so that the generic plan, job and summary logic is tested on small file lists."""
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        real = lanes.load_lanes()
    others = [lane for lane in real["lanes"] if not lane["name"].startswith("shard-")]
    return {**real, "shards": None, "lanes": [BIG_LANE, *others]}


# ----- the marker evaluator -----
@pytest.mark.parametrize(
    ("expression", "names", "expected"),
    [
        ("imm", ["imm"], True),
        ("imm", ["inv"], False),
        ("imm or inv", ["inv"], True),
        ("imm and not slow", ["imm", "slow"], False),
        ("not (imm or inv)", [], True),
        ("imm and (inv or slow)", ["imm", "slow"], True),
    ],
)
def test_the_marker_evaluator(cli, expression, names, expected):
    assert cli.eval_marker_expression(expression, names) is expected


@pytest.mark.parametrize("expression", ["", "imm and", "(imm", "imm inv", "not"])
def test_a_broken_marker_expression_is_an_error(cli, expression):
    with pytest.raises(ValueError):
        cli.eval_marker_expression(expression, [])


# ----- plan phase -----
def test_the_plan_phase_passes_when_every_file_is_in_one_lane_and_a_swarm_file_with_no_marked_id_is_fine(
    cli, table
):
    assert (
        cli.check_plan(table, [], FILES) == []
    )  # tests/swarm/test_s.py has ids marked neither imm nor inv


def _without_swarm(table):
    """The table with the big lane narrowed to tests/a and tests/b, so the swarm file is in no lane."""
    return {
        **table,
        "lanes": [
            {**lane, "selection": {"paths": ["tests/a", "tests/b"]}}
            if lane["name"] == "big"
            else lane
            for lane in table["lanes"]
        ],
    }


def test_one_file_removed_from_every_lane_is_named(cli, table):
    narrowed = _without_swarm(table)
    problems = cli.check_plan(narrowed, [], FILES)
    assert problems == [
        "tests/swarm/test_s.py: the test file is in no lane and no ledger row accounts for its removal"
    ]
    whole = {"files": ["tests/swarm/test_s.py"], "action": "drop"}
    assert cli.check_plan(narrowed, [whole], FILES) == []
    # a keep row explains no removal, and a row for one id does not account for the whole file
    keep = {**whole, "action": "keep"}
    assert cli.check_plan(narrowed, [keep], FILES) == problems
    one_id = {"node_ids": ["tests/swarm/test_s.py::test_s_imm"], "action": "drop"}
    assert cli.check_plan(narrowed, [one_id], FILES) == problems


def test_one_file_in_two_lanes_needs_a_node_level_ledger_row(cli, table):
    doubled = copy.deepcopy(table)
    doubled["lanes"].append(
        {
            "name": "extra",
            "trigger": "per-push",
            "runs_on_event": ["push"],
            "selection": {"paths": ["tests/a"]},
            "artifact": "ci-record-extra",
            "approved_assignment": [],
        }
    )
    problems = cli.check_plan(doubled, [], FILES)
    assert (
        len(problems) == 1
        and "tests/a/test_a.py" in problems[0]
        and "no ledger row" in problems[0]
    )
    assert cli.check_plan(doubled, [DROP_A2], FILES) == []


def test_a_shard_count_above_the_file_count_and_an_empty_list_fail(cli, table):
    with_shards = {**table, "shards": 9}
    assert any(
        "exceeds the file count" in p for p in cli.check_plan(with_shards, [], FILES)
    )
    assert any("empty" in p for p in cli.check_plan({**table, "shards": 2}, [], []))
    assert cli.check_plan({**table, "shards": 3}, [], FILES) == []


# ----- shard lanes -----
MOVE_B = {
    "files": ["tests/b/test_b.py"],
    "action": "move",
    "destination": {"lane": "nightly", "trigger": "scheduled"},
}


def _union(assignment):
    return [path for members in assignment.values() for path in sorted(members)]


def test_shard_sets_are_disjoint_and_together_hold_every_file(cli, table):
    sharded = with_shard_lanes(table, 3)
    assignment = cli.shard_assignment(sharded, FILES, [], {})
    assert list(assignment) == ["shard-0", "shard-1", "shard-2"]
    assert sorted(_union(assignment)) == sorted(FILES)
    assert len(_union(assignment)) == len(set(_union(assignment)))
    assert cli.check_plan(sharded, [], FILES) == []


def test_a_table_without_a_shard_lane_has_an_empty_assignment(cli, table):
    assert cli.shard_assignment(table, FILES, [], {}) == {}


def test_a_shard_lane_without_an_assignment_is_an_error(cli, table):
    lane = with_shard_lanes(table, 2)["lanes"][0]
    with pytest.raises(ValueError, match="shard lane"):
        cli.lane_files(lane, FILES, set())


def test_a_record_of_one_shard_that_collected_a_file_of_another_fails_naming_it(
    cli, table
):
    sharded = with_shard_lanes(table, 3)
    assignment = cli.shard_assignment(sharded, FILES, [], {})
    own = sorted(assignment["shard-1"])
    stray = sorted(assignment["shard-2"])[0]
    assert cli.check_job(_record(_all_ids(*own)), "shard-1", sharded, [], FILES) == []
    problems = cli.check_job(
        _record(_all_ids(*own, stray)), "shard-1", sharded, [], FILES
    )
    assert any(
        "files outside the plan of lane shard-1" in p and stray in p for p in problems
    )


def test_a_shard_with_no_collected_id_fails(cli, table):
    sharded = with_shard_lanes(table, 3)
    planned = sorted(cli.shard_assignment(sharded, FILES, [], {})["shard-0"])
    problems = cli.check_job(_record([]), "shard-0", sharded, [], FILES)
    assert any(
        "planned files with no collected id of lane shard-0" in p and planned[0] in p
        for p in problems
    )


def test_a_file_moved_by_a_ledger_row_is_in_no_shard_and_the_row_accounts_for_it(
    cli, table
):
    sharded = with_shard_lanes(table, 2)
    without = cli.shard_assignment(sharded, FILES, [], {})
    assert "tests/b/test_b.py" in _union(without)
    moved = cli.shard_assignment(sharded, FILES, [MOVE_B], {})
    assert "tests/b/test_b.py" not in _union(moved)
    assert sorted(_union(moved)) == sorted(set(FILES) - {"tests/b/test_b.py"})
    assert cli.check_plan(sharded, [MOVE_B], FILES) == []
    # only a move row to a later trigger removes the file; a keep row for it does not
    keep = {**MOVE_B, "action": "keep"}
    assert "tests/b/test_b.py" in _union(
        cli.shard_assignment(sharded, FILES, [keep], {})
    )


def test_a_shard_count_above_the_file_count_is_reported_and_raises_nothing(cli, table):
    sharded = with_shard_lanes(table, 9)
    assignment = cli.shard_assignment(sharded, FILES, [], {})
    assert sorted(assignment) == [f"shard-{i}" for i in range(9)]
    assert sum(1 for members in assignment.values() if members) == len(FILES)
    assert all(isinstance(members, set) for members in assignment.values())
    problems = cli.check_plan(sharded, [], FILES)
    assert any("the shard count 9 exceeds the file count 3" in p for p in problems)
    assert any(
        "shard lanes with no test file" in p and "shard-8" in p for p in problems
    )


def test_a_shard_count_within_the_inventory_but_above_the_files_left_after_a_move_fails(
    cli, table
):
    sharded = with_shard_lanes(table, 3)
    assert cli.check_plan(sharded, [], FILES) == []
    problems = cli.check_plan(sharded, [MOVE_B], FILES)
    assert any("the shard count 3 exceeds the file count 2" in p for p in problems)


def test_a_file_with_no_timing_entry_weighs_the_mean_and_is_not_dropped(cli, table):
    timings = {
        "files": {
            "tests/a/test_a.py": {"seconds": 10.0, "items": 2},
            "tests/b/test_b.py": {"seconds": 2.0, "items": 1},
        }
    }
    sharded = with_shard_lanes(table, 2)
    assignment = cli.shard_assignment(sharded, FILES, [], timings)
    # the swarm file has no entry and weighs the mean (6.0), so it joins the lighter shard
    assert assignment == {
        "shard-0": {"tests/a/test_a.py"},
        "shard-1": {"tests/b/test_b.py", "tests/swarm/test_s.py"},
    }


def test_a_ledger_that_moves_every_file_leaves_empty_shards_and_fails_the_plan(
    cli, table
):
    sharded = with_shard_lanes(table, 2)
    rows = [{**MOVE_B, "files": list(FILES)}]
    assert cli.shard_assignment(sharded, FILES, rows, {}) == {
        "shard-0": set(),
        "shard-1": set(),
    }
    problems = cli.check_plan(sharded, rows, FILES)
    assert any("shard lanes with no test file: shard-0, shard-1" in p for p in problems)


# ----- job phase -----
def _record(collected, deselected=(), **args):
    return {
        "collected": sorted(collected),
        "deselected": list(deselected),
        "skipped_files": args.pop("skipped", []),
        "args": args,
    }


def _all_ids(*paths):
    return [i for p in paths for i in IDS[p]]


def test_job_phase_passes_for_each_lane_when_collected_matches_the_plan(cli, table):
    big = _record(_all_ids(*FILES))
    assert cli.check_job(big, "big", table, [], FILES) == []
    serial = _record(IDS[SERIAL])
    assert (
        cli.check_job(serial, "lint-serial", table, [], FILES) == []
    )  # the serial file is named by its lane


def test_collected_ids_that_differ_from_the_planned_files_fail(cli, table):
    assert any(
        "planned files with no collected id" in p
        for p in cli.check_job(_record(_all_ids(*FILES[:2])), "big", table, [], FILES)
    )
    stray = _record([*_all_ids(*FILES), f"{SERIAL}::test_v1"])
    assert any(
        "files outside the plan" in p
        for p in cli.check_job(stray, "big", table, [], FILES)
    )


def test_a_planned_file_whose_every_id_is_deselected_needs_a_row_for_each_id(
    cli, table
):
    gone = [
        {"id": i, "markers": []} for i in IDS["tests/swarm/test_s.py"]
    ]  # every id of the file
    record = _record(_all_ids(*FILES[:2]), gone)
    problems = cli.check_job(record, "big", table, [], FILES)
    assert problems and any("no ledger row" in p for p in problems)
    row = {"files": ["tests/swarm/test_s.py"], "action": "drop"}
    assert cli.check_job(record, "big", table, [row], FILES) == []
    partial = [{"node_ids": [gone[0]["id"]], "action": "drop"}]
    assert cli.check_job(record, "big", table, partial, FILES) != []


def test_a_row_that_names_the_whole_file_accounts_for_a_file_with_no_collected_id(
    cli, table
):
    record = _record(_all_ids(*FILES[:2]))
    row = {"files": ["tests/swarm/test_s.py"], "action": "drop"}
    assert cli.check_job(record, "big", table, [row], FILES) == []
    keep = {**row, "action": "keep"}
    assert any(
        "no collected id" in p
        for p in cli.check_job(record, "big", table, [keep], FILES)
    )


def test_a_row_for_one_id_does_not_excuse_the_other_ids_of_the_file(cli, table):
    ids = IDS["tests/swarm/test_s.py"]
    assert len(ids) > 1
    row = {"node_ids": [ids[0]], "action": "drop"}
    # the file collects nothing and nothing says what became of its other ids
    nothing_recorded = _record(_all_ids(*FILES[:2]))
    assert any(
        "no collected id" in p
        for p in cli.check_job(nothing_recorded, "big", table, [row], FILES)
    )
    # one id is deselected with a row, another is deselected without one
    mixed = _record(
        _all_ids(*FILES[:2]),
        [{"id": ids[0], "markers": []}, {"id": ids[1], "markers": []}],
    )
    problems = cli.check_job(mixed, "big", table, [row], FILES)
    assert any("no collected id" in p for p in problems)
    assert any(ids[1] in p and "no ledger row" in p for p in problems)


def test_a_planned_file_skipped_as_a_whole_is_accounted_for(cli, table):
    record = _record(_all_ids(*FILES[:2]), skipped=["tests/swarm/test_s.py"])
    assert cli.check_job(record, "big", table, [], FILES) == []


def test_a_swarm_leg_accepts_every_deselected_id_whose_markers_make_the_expression_false(
    cli, table
):
    deselected = [
        {"id": "tests/swarm/test_s.py::test_s_inv", "markers": ["inv"]},
        {"id": "tests/swarm/test_s.py::test_s_plain", "markers": []},
    ]
    record = _record(["tests/swarm/test_s.py::test_s_imm"], deselected, markexpr="imm")
    assert cli.check_job(record, "swarm-imm", table, [], FILES) == []


def test_a_deselected_id_whose_markers_satisfy_the_expression_needs_a_ledger_row(
    cli, table
):
    deselected = [{"id": "tests/swarm/test_s.py::test_s_imm", "markers": ["imm"]}]
    record = _record([], deselected, keyword="not s_imm")
    problems = cli.check_job(record, "swarm-imm", table, [], FILES)
    assert len(problems) == 1 and "test_s_imm" in problems[0]
    row = {"node_ids": ["tests/swarm/test_s.py::test_s_imm"], "action": "drop"}
    assert cli.check_job(record, "swarm-imm", table, [row], FILES) == []


def test_one_unledgered_explicit_deselect_fails_and_the_row_restores_it(cli, table):
    nodeid = "tests/swarm/test_s.py::test_s_inv"
    record = _record(
        ["tests/swarm/test_s.py::test_s_imm"],
        [{"id": nodeid, "markers": ["inv"]}],
        deselect=[nodeid],
        markexpr="imm",
    )
    problems = cli.check_job(record, "swarm-imm", table, [], FILES)
    assert len(problems) == 1 and nodeid in problems[0]
    drop = {"node_ids": [nodeid], "action": "drop"}
    assert cli.check_job(record, "swarm-imm", table, [drop], FILES) == []


def test_a_run_that_uses_keyword_selection_accounts_for_no_deselected_id_by_marker(
    cli, table
):
    nodeid = "tests/swarm/test_s.py::test_s_inv"
    record = _record(
        ["tests/swarm/test_s.py::test_s_imm"],
        [{"id": nodeid, "markers": ["inv"]}],
        keyword="not x",
        markexpr="imm",
    )
    problems = cli.check_job(record, "swarm-imm", table, [], FILES)
    assert len(problems) == 1 and nodeid in problems[0]
    drop = {"node_ids": [nodeid], "action": "drop"}
    assert cli.check_job(record, "swarm-imm", table, [drop], FILES) == []
    keep = {**drop, "action": "keep"}
    assert cli.check_job(record, "swarm-imm", table, [keep], FILES) == problems


@pytest.mark.parametrize(("lane", "paths"), [("big", FILES), ("lint-serial", [SERIAL])])
def test_any_unledgered_deselected_id_in_a_lane_without_a_marker_expression_fails(
    cli, table, lane, paths
):
    ids = _all_ids(*paths)
    record = _record(ids[1:], [{"id": ids[0], "markers": ["imm"]}])
    problems = cli.check_job(record, lane, table, [], FILES)
    assert any("no marker expression" in p and ids[0] in p for p in problems)


def test_a_new_ignore_must_be_in_the_exclusion_source(cli, table):
    base = _all_ids(*FILES)
    assert cli.check_job(_record(base, ignore=[SERIAL]), "big", table, [], FILES) == []
    assert any(
        "new ignore" in p
        for p in cli.check_job(
            _record(base, ignore=["tests/a"]), "big", table, [], FILES
        )
    )
    assert any(
        "ignore-glob" in p
        for p in cli.check_job(
            _record(base, ignore_glob=["tests/a/*"]), "big", table, [], FILES
        )
    )


# ----- summary phase -----
LANE_JOBS = {
    "big": "test",
    "swarm-imm": "swarm-marker-matrix",
    "swarm-inv": "swarm-marker-matrix",
    "lint-serial": "lint",
}
LANE_ARTIFACT = {
    "big": "ci-record-big",
    "swarm-imm": "ci-record-swarm-imm",
    "swarm-inv": "ci-record-swarm-inv",
    "lint-serial": "ci-record-lint-serial",
}


def _write_lane(
    root: Path, lane: str, collected, attempt="1", commit="c0ffee", run_id="77", **extra
):
    folder = root / LANE_ARTIFACT.get(lane, f"ci-record-{lane}")
    folder.mkdir(parents=True, exist_ok=True)
    body = {
        "schema": "ci-record/1",
        "commit": commit,
        "run_id": run_id,
        "run_attempt": attempt,
        "job": LANE_JOBS.get(lane, "shard"),
        "lane": lane,
        "collected": sorted(collected),
        "deselected": [],
    }
    body.update(extra)
    (folder / "record.json").write_text(json.dumps(body), encoding="utf-8")


def _records(tmp_path: Path, **per_lane):
    root = tmp_path / "records"
    root.mkdir()
    defaults = {
        "big": _all_ids(*FILES),
        "swarm-imm": ["tests/swarm/test_s.py::test_s_imm"],
        "swarm-inv": ["tests/swarm/test_s.py::test_s_inv"],
        "lint-serial": IDS[SERIAL],
    }
    defaults.update(per_lane)
    for lane, collected in defaults.items():
        if collected is not None:
            _write_lane(root, lane, collected)
    return root


def _summary(cli, table, rows, root, attempt="1", needs=None):
    return cli.check_summary(
        root, table, rows, "c0ffee", "77", attempt, "push", needs or {}
    )


KEEP_INV = {
    **KEEP_IMM,
    "node_ids": ["tests/swarm/test_s.py::test_s_inv"],
    "destination": ["big", "swarm-inv"],
}


def test_summary_passes_when_every_record_is_current_and_overlaps_have_rows(
    cli, table, tmp_path
):
    problems, notes = _summary(cli, table, [KEEP_IMM, KEEP_INV], _records(tmp_path))
    assert problems == []
    assert sorted(notes) == sorted(
        f"record {lane}: attempt 1" for lane in LANE_JOBS
    )  # the attempt of every record is printed


def test_one_id_collected_by_two_per_push_lanes_needs_a_ledger_row(
    cli, table, tmp_path
):
    root = _records(tmp_path)
    problems, _ = _summary(cli, table, [KEEP_INV], root)
    assert (
        len(problems) == 1
        and "test_s_imm" in problems[0]
        and "two per-push lanes" in problems[0]
    )


def test_a_ledger_destination_that_runs_on_the_event_and_did_not_collect_the_id_fails(
    cli, table, tmp_path
):
    root = _records(tmp_path, **{"swarm-imm": []})
    problems, _ = _summary(cli, table, [KEEP_IMM, KEEP_INV], root)
    assert any(
        "swarm-imm" in p and "did not collect" in p and "test_s_imm" in p
        for p in problems
    )
    second = tmp_path / "second"
    second.mkdir()
    assert _summary(cli, table, [KEEP_IMM, KEEP_INV], _records(second))[0] == []


def test_a_later_trigger_destination_must_match_the_approved_assignment(
    cli, table, tmp_path
):
    later = copy.deepcopy(table)
    later["lanes"].append(
        {
            "name": "nightly",
            "trigger": "scheduled",
            "runs_on_event": ["schedule"],
            "selection": {"paths": ["tests/b"]},
            "artifact": "ci-record-nightly",
            "approved_assignment": ["tests/b/test_b.py"],
        }
    )
    move = {
        "files": ["tests/b/test_b.py"],
        "action": "move",
        "destination": {"lane": "nightly", "trigger": "scheduled"},
    }
    differs = {
        "files": ["tests/a/test_a.py"],
        "action": "move",
        "destination": {"lane": "nightly", "trigger": "scheduled"},
    }
    root = _records(tmp_path)
    assert _summary(cli, later, [KEEP_IMM, KEEP_INV, move], root)[0] == []
    problems, _ = _summary(cli, later, [KEEP_IMM, KEEP_INV, differs], root)
    assert any(
        "approved assignment" in p and "tests/a/test_a.py" in p for p in problems
    )


def test_a_withheld_record_stays_red_whatever_the_ledger_says(cli, table, tmp_path):
    root = _records(tmp_path, **{"lint-serial": None})
    rows = [KEEP_IMM, KEEP_INV, DROP_A2, {"files": [SERIAL], "action": "drop"}]
    problems, _ = _summary(cli, table, rows, root)
    assert any("ci-record-lint-serial/record.json is missing" in p for p in problems)


def test_an_incomplete_record_is_red(cli, table, tmp_path):
    root = _records(tmp_path)
    body = json.loads(
        (root / "ci-record-big" / "record.json").read_text(encoding="utf-8")
    )
    del body["run_attempt"]
    (root / "ci-record-big" / "record.json").write_text(
        json.dumps(body), encoding="utf-8"
    )
    problems, _ = _summary(cli, table, [KEEP_IMM, KEEP_INV], root)
    assert any("incomplete" in p and "run_attempt" in p for p in problems)


def test_an_empty_records_folder_and_one_record_out_of_four_are_red(
    cli, table, tmp_path
):
    empty = tmp_path / "empty"
    empty.mkdir()
    problems, _ = _summary(cli, table, [KEEP_IMM, KEEP_INV], empty)
    assert len([p for p in problems if "is missing" in p]) == 4
    one = tmp_path / "one"
    one.mkdir()
    _write_lane(one, "big", _all_ids(*FILES))
    problems, _ = _summary(cli, table, [KEEP_IMM, KEEP_INV], one)
    assert len([p for p in problems if "is missing" in p]) == 3


def test_a_record_of_another_commit_or_run_is_red(cli, table, tmp_path):
    root = _records(tmp_path)
    _write_lane(root, "big", _all_ids(*FILES), commit="deadbeef")
    problems, _ = _summary(cli, table, [KEEP_IMM, KEEP_INV], root)
    assert any("another run or commit" in p for p in problems)


def test_a_partial_rerun_passes_for_a_successful_job_and_fails_for_a_failed_one(
    cli, table, tmp_path
):
    root = _records(tmp_path)
    for lane in (
        "swarm-imm",
        "swarm-inv",
        "lint-serial",
    ):  # these jobs ran again in attempt 2
        _write_lane(
            root,
            lane,
            json.loads(
                (root / LANE_ARTIFACT[lane] / "record.json").read_text(encoding="utf-8")
            )["collected"],
            attempt="2",
        )
    needs_ok = {"test": {"result": "success"}}
    problems, notes = _summary(
        cli, table, [KEEP_IMM, KEEP_INV], root, attempt="2", needs=needs_ok
    )
    assert problems == [] and "record big: attempt 1" in notes
    problems, _ = _summary(
        cli,
        table,
        [KEEP_IMM, KEEP_INV],
        root,
        attempt="2",
        needs={"test": {"result": "failure"}},
    )
    assert any("attempt 1, not 2" in p and "'failure'" in p for p in problems)


def _shard_records(tmp_path: Path, per_shard: dict[str, list[str]]) -> Path:
    """Records of the three shard lanes and of the other three lanes of the sharded table."""
    root = tmp_path / "records"
    root.mkdir()
    lanes_ids = {
        "swarm-imm": ["tests/swarm/test_s.py::test_s_imm"],
        "swarm-inv": ["tests/swarm/test_s.py::test_s_inv"],
        "lint-serial": IDS[SERIAL],
        **per_shard,
    }
    for lane, collected in lanes_ids.items():
        _write_lane(root, lane, collected)
    return root


def _three_shards():
    return {
        "shard-0": _all_ids("tests/a/test_a.py"),
        "shard-1": _all_ids("tests/b/test_b.py"),
        "shard-2": _all_ids("tests/swarm/test_s.py"),
    }


def test_a_keep_row_naming_the_group_is_met_by_any_shard_lane_that_collected_the_id(
    cli, table, tmp_path
):
    sharded = with_shard_lanes(table, 3)
    root = _shard_records(tmp_path, _three_shards())
    problems, notes = _summary(cli, sharded, [KEEP_IMM, KEEP_INV], root)
    assert problems == []
    assert "record shard-2: attempt 1" in notes


def test_a_keep_row_naming_the_group_fails_naming_it_when_no_shard_collected_the_id(
    cli, table, tmp_path
):
    sharded = with_shard_lanes(table, 3)
    root = _shard_records(tmp_path, {**_three_shards(), "shard-2": []})
    problems, _ = _summary(cli, sharded, [KEEP_IMM, KEEP_INV], root)
    assert any(
        "lane group big" in p and "did not collect" in p and "test_s_imm" in p
        for p in problems
    )
    # a keep row that names a single lane behaves as before
    only_swarm = {**KEEP_IMM, "destination": ["swarm-imm"]}
    assert _summary(cli, sharded, [only_swarm, KEEP_INV], root)[0] == [
        p for p in problems if "ledger row 2" in p
    ]


def _real_keep_ids(cli, rows, lane):
    """The ids (a whole file as ``<file>::x``) that the real keep rows send to ``lane``."""
    ids = []
    for row in rows:
        destination = row.get("destination")
        if row.get("action") == "keep" and lane in (destination or []):
            ids += list(row.get("node_ids") or [])
            ids += [f"{f}::x" for f in row.get("files") or []]
    return sorted(set(ids))


def test_the_real_ledger_passes_with_records_that_follow_the_real_table_and_names_the_group(
    cli, tmp_path
):
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        real = lanes.load_lanes()
    rows = cli.load_ledger()
    swarm = {
        lane: _real_keep_ids(cli, rows, lane) for lane in ("swarm-imm", "swarm-inv")
    }
    shared = sorted({*swarm["swarm-imm"], *swarm["swarm-inv"]})
    assert shared, "the real ledger holds keep rows for the swarm lanes"
    big = _real_keep_ids(cli, rows, "big")
    assert set(shared) <= set(big)

    ok = tmp_path / "ok"
    ok.mkdir()
    per_lane = {f"shard-{i}": [] for i in range(real["shards"])}
    per_lane["shard-1"] = (
        big  # one shard lane holds every id the real keep rows name for `big`
    )
    per_lane.update(swarm)
    per_lane["lint-serial"] = IDS[SERIAL]
    for lane, collected in per_lane.items():
        _write_lane(ok, lane, collected)
    problems, _ = _summary(cli, real, rows, ok)
    assert problems == []
    # no shard lane collected the swarm ids: the group `big` is named
    gone = tmp_path / "gone"
    gone.mkdir()
    for lane in swarm:
        _write_lane(gone, lane, swarm[lane])
    for i in range(real["shards"]):
        _write_lane(gone, f"shard-{i}", [])
    _write_lane(gone, "lint-serial", IDS[SERIAL])
    problems, _ = _summary(cli, real, rows, gone)
    assert any("destination lane group big" in p for p in problems)


def test_a_group_with_no_loaded_record_is_skipped_like_an_absent_lane(
    cli, table, tmp_path
):
    sharded = with_shard_lanes(table, 3)
    root = _shard_records(tmp_path, {})  # no shard record at all
    problems, _ = _summary(cli, sharded, [KEEP_IMM, KEEP_INV], root)
    assert len([p for p in problems if "is missing" in p]) == 3
    assert not any("lane group big" in p for p in problems)


# ----- compare -----
def _outcome_folder(root: Path, name: str, outcomes: dict[str, str], lane="big"):
    folder = root / name / LANE_ARTIFACT.get(lane, f"ci-record-{lane}")
    folder.mkdir(parents=True)
    (folder / "record.json").write_text(
        json.dumps({"collected": sorted(outcomes)}), encoding="utf-8"
    )
    items = {
        i: {"setup": 0.0, "call": 0.1, "teardown": 0.0, "outcome": o}
        for i, o in outcomes.items()
        if o != "not-run"
    }
    (folder / "timing-main.json").write_text(
        json.dumps({"items": items}), encoding="utf-8"
    )


def _compare(cli, table, rows, tmp_path, before, after):
    _outcome_folder(tmp_path, "base", before)
    _outcome_folder(tmp_path, "cand", after)
    narrowed = {
        **table,
        "lanes": [lane for lane in table["lanes"] if lane["name"] == "big"],
    }
    problems, _ = cli.check_compare(
        tmp_path / "base", tmp_path / "cand", narrowed, rows
    )
    return problems


def test_every_difference_between_candidate_and_baseline_needs_a_ledger_row(
    cli, table, tmp_path
):
    before = {
        "tests/a/test_a.py::test_a1": "passed",
        "tests/a/test_a.py::test_a2": "passed",
        SERIAL + "::test_v1": "passed",
    }
    after = {"tests/a/test_a.py::test_a1": "failed", SERIAL + "::test_v1": "passed"}
    problems = _compare(cli, table, [], tmp_path, before, after)
    assert (
        len(problems) == 1
        and "test_a2: only in the baseline" in problems[0]
        and "test_a1: passed became failed" in problems[0]
    )
    again = tmp_path / "second"
    again.mkdir()
    rows = [DROP_A2, {"node_ids": ["tests/a/test_a.py::test_a1"], "action": "reduce"}]
    assert _compare(cli, table, rows, again, before, after) == []


def test_a_keep_row_does_not_explain_a_removed_test(cli, table, tmp_path):
    before = {
        "tests/a/test_a.py::test_a1": "passed",
        "tests/a/test_a.py::test_a2": "passed",
    }
    after = {"tests/a/test_a.py::test_a1": "passed"}
    keep = {**KEEP_IMM, "node_ids": ["tests/a/test_a.py::test_a2"]}
    problems = _compare(cli, table, [keep], tmp_path, before, after)
    assert len(problems) == 1 and "test_a2: only in the baseline" in problems[0]


def test_a_node_id_with_a_colon_and_space_in_its_parameter_is_matched_whole(
    cli, table, tmp_path
):
    nodeid = "tests/a/test_a.py::test_a1[fix: use git for hooks]"
    before = {nodeid: "passed", "tests/a/test_a.py::test_a2": "passed"}
    after = {"tests/a/test_a.py::test_a2": "passed"}
    assert len(_compare(cli, table, [], tmp_path, before, after)) == 1
    again = tmp_path / "second"
    again.mkdir()
    row = {"node_ids": [nodeid], "action": "drop"}
    assert _compare(cli, table, [row], again, before, after) == []


def test_a_baseline_with_a_not_run_id_is_rejected_as_a_comparison_input(
    cli, table, tmp_path
):
    before = {
        "tests/a/test_a.py::test_a1": "passed",
        "tests/a/test_a.py::test_a2": "not-run",
    }
    problems = _compare(cli, table, [], tmp_path, before, dict(before))
    assert (
        len(problems) == 1
        and "not-run" in problems[0]
        and "rejected as a comparison input" in problems[0]
    )


# ----- compare of a split candidate with a one-lane baseline -----
BEFORE = {
    "tests/a/test_a.py::test_a1": "passed",
    "tests/a/test_a.py::test_a2": "passed",
    "tests/b/test_b.py::test_b1": "passed",
}
SERIAL_BEFORE = {f"{SERIAL}::test_v1": "passed", f"{SERIAL}::test_v2": "passed"}


def _split_compare(
    cli,
    table,
    tmp_path,
    per_shard,
    rows=(),
    expected=None,
    before=BEFORE,
    serial_after=SERIAL_BEFORE,
):
    """The baseline holds ``ci-record-big`` and ``ci-record-lint-serial``; the candidate three shard folders."""
    sharded = with_shard_lanes(table, 3)
    narrowed = {
        **sharded,
        "lanes": [
            lane
            for lane in sharded["lanes"]
            if lane["name"].startswith("shard-") or lane["name"] == "lint-serial"
        ],
    }
    _outcome_folder(tmp_path, "base", before, lane="big")
    _outcome_folder(tmp_path, "base", SERIAL_BEFORE, lane="lint-serial")
    for lane, outcomes in per_shard.items():
        _outcome_folder(tmp_path, "cand", outcomes, lane=lane)
    _outcome_folder(tmp_path, "cand", serial_after, lane="lint-serial")
    return cli.check_compare(
        tmp_path / "base", tmp_path / "cand", narrowed, list(rows), expected
    )


def _by_shard(outcomes):
    names = sorted(outcomes)
    return {f"shard-{i}": {n: outcomes[n] for n in names[i::3]} for i in range(3)}


def test_a_split_candidate_with_every_id_and_outcome_matches_the_one_lane_baseline(
    cli, table, tmp_path
):
    problems, notes = _split_compare(cli, table, tmp_path, _by_shard(BEFORE))
    assert problems == [] and notes == []


def test_an_id_missing_from_every_shard_shows_as_only_in_the_baseline_by_group(
    cli, table, tmp_path
):
    after = {k: v for k, v in BEFORE.items() if not k.endswith("test_a2")}
    problems, _ = _split_compare(cli, table, tmp_path, _by_shard(after))
    assert len(problems) == 1
    assert "lane group big" in problems[0]
    assert "test_a2: only in the baseline" in problems[0]


def test_a_changed_outcome_in_one_shard_is_reported(cli, table, tmp_path):
    after = {**BEFORE, "tests/b/test_b.py::test_b1": "failed"}
    problems, _ = _split_compare(cli, table, tmp_path, _by_shard(after))
    assert len(problems) == 1 and "test_b1: passed became failed" in problems[0]


def test_the_serial_hook_lane_is_compared_as_its_own_entry(cli, table, tmp_path):
    lost = {f"{SERIAL}::test_v1": "passed"}
    problems, _ = _split_compare(
        cli, table, tmp_path, _by_shard(BEFORE), serial_after=lost
    )
    assert len(problems) == 1
    assert problems[0].startswith("lane lint-serial:") and "test_v2" in problems[0]


def test_an_id_in_two_shard_records_and_a_missing_shard_record_are_problems(
    cli, table, tmp_path
):
    shards = _by_shard(BEFORE)
    shards["shard-1"] = {**shards["shard-1"], **shards["shard-0"]}
    problems, _ = _split_compare(cli, table, tmp_path, shards)
    assert any("ids with an outcome in two lane records" in p for p in problems)
    second = tmp_path / "second"
    second.mkdir()
    fewer = _by_shard(BEFORE)
    del fewer["shard-2"]
    problems, _ = _split_compare(cli, table, second, fewer)
    assert any("shard-2" in p and "missing" in p for p in problems)
    assert all("lane group big" in p for p in problems if "missing" in p)


def _shard_folders(root: Path, name: str, count: int, outcomes: dict[str, str]):
    names = sorted(outcomes)
    for i in range(count):
        _outcome_folder(
            root, name, {n: outcomes[n] for n in names[i::count]}, lane=f"shard-{i}"
        )
    _outcome_folder(root, name, SERIAL_BEFORE, lane="lint-serial")


def _three_shard_table(table):
    sharded = with_shard_lanes(table, 3)
    keep = [
        lane
        for lane in sharded["lanes"]
        if lane["name"].startswith("shard-") or lane["name"] == "lint-serial"
    ]
    return {**sharded, "lanes": keep}


def test_a_baseline_with_more_shard_records_than_the_table_names_is_rejected(
    cli, table, tmp_path
):
    """An eight-shard baseline against a table of fewer shards must not ignore the extra record."""
    sharded = _three_shard_table(table)
    _shard_folders(tmp_path, "base", 4, BEFORE)
    _shard_folders(tmp_path, "cand", 3, BEFORE)
    problems, _ = cli.check_compare(tmp_path / "base", tmp_path / "cand", sharded, [])
    assert len(problems) == 1
    assert "lane group big" in problems[0] and "ci-record-shard-3" in problems[0]
    # the same sets with matching counts compare clean
    second = tmp_path / "second"
    second.mkdir()
    _shard_folders(second, "base", 3, BEFORE)
    _shard_folders(second, "cand", 3, BEFORE)
    assert cli.check_compare(second / "base", second / "cand", sharded, []) == ([], [])


def test_a_candidate_with_more_shard_records_than_the_table_names_is_rejected(
    cli, table, tmp_path
):
    sharded = _three_shard_table(table)
    _shard_folders(tmp_path, "base", 3, BEFORE)
    _shard_folders(tmp_path, "cand", 4, BEFORE)
    problems, _ = cli.check_compare(tmp_path / "base", tmp_path / "cand", sharded, [])
    assert len(problems) == 1 and "ci-record-shard-3" in problems[0]


def test_an_id_only_in_the_baseline_whose_file_is_expected_passes_with_a_note(
    cli, table, tmp_path
):
    after = {k: v for k, v in BEFORE.items() if "test_b.py" not in k}
    expected = {"tests/b/test_b.py": "the file was deleted in this pull request"}
    problems, notes = _split_compare(
        cli, table, tmp_path, _by_shard(after), expected=expected
    )
    assert problems == []
    assert notes == [
        "expected: tests/b/test_b.py::test_b1 (the file was deleted in this pull request)"
    ]
    # the same difference without the file in the input fails
    second = tmp_path / "second"
    second.mkdir()
    problems, notes = _split_compare(cli, table, second, _by_shard(after))
    assert len(problems) == 1 and "test_b1: only in the baseline" in problems[0]
    assert notes == []


def test_an_expected_file_does_not_cover_a_changed_outcome_or_an_unlisted_file(
    cli, table, tmp_path
):
    expected = {"tests/b/test_b.py": "renamed"}
    changed = {**BEFORE, "tests/b/test_b.py::test_b1": "failed"}
    problems, notes = _split_compare(
        cli, table, tmp_path, _by_shard(changed), expected=expected
    )
    assert len(problems) == 1 and "test_b1: passed became failed" in problems[0]
    assert notes == ["unused expected entry: tests/b/test_b.py"]
    second = tmp_path / "second"
    second.mkdir()
    after = {k: v for k, v in BEFORE.items() if "test_a.py" not in k}
    problems, _ = _split_compare(
        cli, table, second, _by_shard(after), expected=expected
    )
    assert len(problems) == 1 and "test_a1: only in the baseline" in problems[0]


def test_an_expected_node_id_covers_only_that_id_and_a_ledger_row_still_counts(
    cli, table, tmp_path
):
    after = {k: v for k, v in BEFORE.items() if "test_a" not in k}
    expected = {"tests/a/test_a.py::test_a1": ""}
    problems, notes = _split_compare(
        cli, table, tmp_path, _by_shard(after), expected=expected
    )
    assert len(problems) == 1 and "test_a2: only in the baseline" in problems[0]
    assert "test_a1" not in problems[0]
    assert notes == ["expected: tests/a/test_a.py::test_a1 (no reason given)"]
    second = tmp_path / "second"
    second.mkdir()
    problems, _ = _split_compare(
        cli, table, second, _by_shard(after), rows=[DROP_A2], expected=expected
    )
    assert problems == []


def test_the_compare_command_prints_the_expected_notes_and_exits_zero(
    cli, tmp_path, capsys
):
    count = cli.lanes.load_lanes()["shards"]
    for lane, outcomes in {
        "big": BEFORE,
        "swarm-imm": {},
        "swarm-inv": {},
        "lint-serial": SERIAL_BEFORE,
    }.items():
        _outcome_folder(tmp_path, "base", outcomes, lane=lane)
    candidate = {f"shard-{i}": {} for i in range(count)}
    candidate["shard-0"] = {k: v for k, v in BEFORE.items() if "test_b.py" not in k}
    candidate.update({"swarm-imm": {}, "swarm-inv": {}, "lint-serial": SERIAL_BEFORE})
    for lane, outcomes in candidate.items():
        _outcome_folder(tmp_path, "cand", outcomes, lane=lane)
    expected = tmp_path / "expected.txt"
    expected.write_text("tests/b/test_b.py\tdeleted here\n", encoding="utf-8")
    command = ["check", "--phase", "compare"]
    command += ["--baseline-records", str(tmp_path / "base")]
    command += ["--candidate-records", str(tmp_path / "cand")]
    assert cli.main(command) == 1
    assert "test_b1: only in the baseline" in capsys.readouterr().out
    assert cli.main([*command, "--expected", str(expected)]) == 0
    out = capsys.readouterr().out
    assert "expected: tests/b/test_b.py::test_b1 (deleted here)" in out
    assert "check compare: ok" in out


OLD_B1 = "tests/b/test_b.py::test_b1"
NEW_B1 = "tests/b/test_b.py::test_b1_renamed"
RENAME_B1 = f"{OLD_B1} -> {NEW_B1}"


def _b1_renamed(outcome):
    """``BEFORE`` with ``test_b1`` under its new name, with ``outcome``."""
    return {**{k: v for k, v in BEFORE.items() if k != OLD_B1}, NEW_B1: outcome}


def _compare_command(
    cli,
    tmp_path,
    after_big,
    expected_text,
    skipped=(),
    rows=None,
    skipped_in="shard-0",
):
    """``check --phase compare`` over made-up records of every real lane; returns the exit code.

    ``skipped`` are the files the candidate lane ``skipped_in`` lists as skipped as a whole; ``rows``
    replaces the real ledger."""
    for lane, outcomes in {
        "big": BEFORE,
        "swarm-imm": {},
        "swarm-inv": {},
        "lint-serial": SERIAL_BEFORE,
    }.items():
        _outcome_folder(tmp_path, "base", outcomes, lane=lane)
    candidate = {f"shard-{i}": {} for i in range(cli.lanes.load_lanes()["shards"])}
    candidate["shard-0"] = after_big
    candidate.update({"swarm-imm": {}, "swarm-inv": {}, "lint-serial": SERIAL_BEFORE})
    for lane, outcomes in candidate.items():
        _outcome_folder(tmp_path, "cand", outcomes, lane=lane)
    record = tmp_path / "cand" / f"ci-record-{skipped_in}" / "record.json"
    body = json.loads(record.read_text(encoding="utf-8"))
    body["skipped_files"] = list(skipped)
    record.write_text(json.dumps(body), encoding="utf-8")
    expected = tmp_path / "expected.txt"
    expected.write_text(expected_text, encoding="utf-8")
    command = ["check", "--phase", "compare", "--expected", str(expected)]
    command += ["--baseline-records", str(tmp_path / "base")]
    command += ["--candidate-records", str(tmp_path / "cand")]
    if rows is not None:
        ledger = tmp_path / "ledger.yaml"
        ledger.write_text(json.dumps(rows), encoding="utf-8")
        command += ["--ledger", str(ledger)]
    return cli.main(command)


def test_the_command_accepts_a_rename_that_keeps_its_result(cli, tmp_path, capsys):
    after = _b1_renamed("passed")
    assert _compare_command(cli, tmp_path, after, f"{RENAME_B1}\tclearer name\n") == 0
    assert f"expected: {RENAME_B1} (clearer name)" in capsys.readouterr().out


@pytest.mark.parametrize("outcome", ["passed", "skipped"])
def test_a_rename_with_the_same_result_is_one_note_that_names_both_ids(
    cli, table, tmp_path, outcome
):
    problems, notes = _split_compare(
        cli,
        table,
        tmp_path,
        _by_shard(_b1_renamed(outcome)),
        expected={RENAME_B1: "renamed"},
        before={**BEFORE, OLD_B1: outcome},
    )
    assert problems == [] and notes == [f"expected: {RENAME_B1} (renamed)"]


@pytest.mark.parametrize(
    "old, new, rows, accepted",
    [
        ("passed", "skipped", [], False),
        ("skipped", "passed", [], False),
        ("skipped", "passed", [{"node_ids": [OLD_B1], "action": "reduce"}], True),
        ("skipped", "passed", [{"node_ids": [NEW_B1], "action": "reduce"}], True),
        ("passed", "failed", [{"node_ids": [OLD_B1], "action": "reduce"}], False),
    ],
)
def test_a_rename_with_a_changed_result_needs_a_ledger_row(
    cli, table, tmp_path, old, new, rows, accepted
):
    problems, _ = _split_compare(
        cli,
        table,
        tmp_path,
        _by_shard(_b1_renamed(new)),
        rows=rows,
        expected={RENAME_B1: ""},
        before={**BEFORE, OLD_B1: old},
    )
    if accepted:
        assert problems == []
    else:
        assert len(problems) == 1
        assert f"{RENAME_B1}: {old} became {new}" in problems[0]


@pytest.mark.parametrize(
    "before, after, difference",
    [
        # the old id is still collected
        (BEFORE, {**BEFORE, NEW_B1: "passed"}, f"{NEW_B1}: only in the candidate"),
        # the new id was there before
        (
            {**BEFORE, NEW_B1: "passed"},
            _b1_renamed("passed"),
            f"{OLD_B1}: only in the baseline",
        ),
    ],
)
def test_a_rename_line_that_does_not_apply_is_unused_and_hides_nothing(
    cli, table, tmp_path, before, after, difference
):
    problems, notes = _split_compare(
        cli,
        table,
        tmp_path,
        _by_shard(after),
        expected={RENAME_B1: ""},
        before=before,
    )
    assert len(problems) == 1 and difference in problems[0]
    assert notes == [f"unused expected entry: {RENAME_B1}"]


def test_a_passed_test_that_is_skipped_under_a_plainly_listed_new_name_fails(
    cli, tmp_path, capsys
):
    listed = f"{OLD_B1}\n{NEW_B1}\n"
    assert _compare_command(cli, tmp_path, _b1_renamed("skipped"), listed) == 1
    out = capsys.readouterr().out
    assert f"expected: {OLD_B1} (no reason given)" in out
    assert f"{NEW_B1}: only in the candidate, skipped" in out


def test_a_passed_test_that_is_skipped_under_a_paired_new_name_fails(
    cli, tmp_path, capsys
):
    after = _b1_renamed("skipped")
    assert _compare_command(cli, tmp_path, after, f"{RENAME_B1}\n") == 1
    assert f"{RENAME_B1}: passed became skipped" in capsys.readouterr().out


NEW_TEST = "tests/b/test_b.py::test_new"


@pytest.mark.parametrize(
    "expected, rows",
    [
        ({NEW_TEST: ""}, []),
        ({"tests/b/test_b.py": ""}, []),
        ({}, [{"node_ids": [NEW_TEST], "action": "drop"}]),
    ],
)
def test_nothing_accepts_a_new_test_that_did_not_pass(
    cli, table, tmp_path, expected, rows
):
    after = {**BEFORE, NEW_TEST: "skipped"}
    problems, _ = _split_compare(
        cli, table, tmp_path, _by_shard(after), rows=rows, expected=expected
    )
    assert len(problems) == 1
    assert f"{NEW_TEST}: only in the candidate, skipped" in problems[0]
    assert "no ledger row" not in problems[0]


def test_a_listed_new_test_that_passed_is_a_note(cli, table, tmp_path):
    after = {**BEFORE, NEW_TEST: "passed"}
    problems, notes = _split_compare(
        cli, table, tmp_path, _by_shard(after), expected={NEW_TEST: "added"}
    )
    assert problems == [] and notes == [f"expected: {NEW_TEST} (added)"]


MOVED = "tests/b/test_moved.py"


@pytest.mark.parametrize(
    "listed, rows",
    [
        (f"{OLD_B1}\n{MOVED}::test_b1\n", None),
        (f"{OLD_B1}\n{MOVED}\n", None),
        (
            f"{OLD_B1} -> {MOVED}::test_b1\n",
            [{**DROP_A2, "node_ids": [OLD_B1]}],
        ),
    ],
)
@pytest.mark.parametrize("skipped_in", ["first shard", "last shard", "lint-serial"])
def test_a_test_renamed_into_a_file_that_is_skipped_as_a_whole_fails(
    cli, tmp_path, capsys, listed, rows, skipped_in
):
    last = f"shard-{cli.lanes.load_lanes()['shards'] - 1}"
    lane = {"first shard": "shard-0", "last shard": last}.get(skipped_in, skipped_in)
    after = {k: v for k, v in BEFORE.items() if k != OLD_B1}
    code = _compare_command(
        cli, tmp_path, after, listed, skipped=[MOVED], rows=rows, skipped_in=lane
    )
    out = capsys.readouterr().out
    assert code == 1
    assert OLD_B1 in out and MOVED in out
    assert f"{MOVED} was skipped as a whole" in out


def test_the_expected_file_is_read_with_a_tab_before_the_reason(cli, tmp_path):
    path = tmp_path / "expected.txt"
    entry = "tests/a/test_a.py::test_x[a # b]"
    path.write_text(
        "# the removed tests of this pull request\n"
        "\n"
        "tests/b/test_b.py\tdeleted with the module\n"
        f"{entry}\trenamed to test_y[a # b]\n"
        "tests/c/test_c.py\n",
        encoding="utf-8",
    )
    assert cli.load_expected(path) == {
        "tests/b/test_b.py": "deleted with the module",
        entry: "renamed to test_y[a # b]",
        "tests/c/test_c.py": "",
    }
    with pytest.raises(cli.InputError):
        cli.load_expected(tmp_path / "none.txt")


def test_a_rename_line_is_one_entry_that_holds_two_ids(cli, tmp_path):
    path = tmp_path / "expected.txt"
    old = "tests/a/test_a.py::test_x[a -> b]"
    new = "tests/a/test_a.py::TestY::test_y[a -> b]"
    short = "tests/a/test_a.py::test_a1 -> tests/a/test_a.py::test_a2"
    plain = "tests/a/test_a.py::test_z[a -> b.py::c]"
    nested = "tests/a/test_a.py::test_z[[a] -> b.py::c]"
    path.write_text(
        f"{old} -> {new}\tmoved into a class\n{short}\n{plain}\n{nested}\ntests/b/test_b.py\n",
        encoding="utf-8",
    )
    assert cli.load_expected(path) == {
        f"{old} -> {new}": "moved into a class",
        short: "",
        plain: "",
        nested: "",
        "tests/b/test_b.py": "",
    }
    assert cli._rename(f"{old} -> {new}") == (old, new)
    assert cli._rename(plain) is None
    assert cli._rename(nested) is None
    assert cli._rename("tests/b/test_b.py") is None


@pytest.mark.parametrize("param", ["['a[b'-False]", "[a]b]", "[[a] -> b]"])
def test_a_renamed_id_with_odd_brackets_in_its_parameter_is_read(cli, param):
    old = f"tests/a/test_a.py::test_x{param}"
    new = f"tests/a/test_a.py::test_y{param}"
    assert cli._rename(f"{old} -> {new}") == (old, new)


@pytest.mark.parametrize("folder", ["tests/my tests", "my tests/a b"])
def test_a_rename_line_whose_path_holds_a_space_is_read(cli, folder):
    old, new = f"{folder}/test_x.py::old", f"{folder}/test_x.py::TestY::new[a b]"
    assert cli._rename(f"{old} -> {new}") == (old, new)
    # two spaces after the arrow: the second one is not part of the new id
    assert cli._rename(f"{old} ->  {new}") is None


def test_an_id_that_spells_out_a_rename_line_is_read_as_one(cli):
    # A plain id with this text cannot be told apart from the rename line.
    assert cli._rename("a.py::t[x] -> b.py::u[y]") == ("a.py::t[x]", "b.py::u[y]")


@pytest.mark.parametrize("shared", ["", "[a[b]"])
@pytest.mark.parametrize(
    "second", [("test_a1", "test_a3"), ("test_a3", "test_a2"), ("test_a1", "test_a2")]
)
def test_two_rename_lines_that_reuse_an_id_are_unreadable_input(
    cli, tmp_path, second, shared
):
    path = tmp_path / "expected.txt"
    prefix = "tests/a/test_a.py::"
    path.write_text(
        "".join(
            f"{prefix}{old}{shared} -> {prefix}{new}{shared}\n"
            for old, new in (("test_a1", "test_a2"), second)
        ),
        encoding="utf-8",
    )
    with pytest.raises(cli.InputError, match="more than one rename line"):
        cli.load_expected(path)
    command = ["check", "--phase", "compare", "--expected", str(path)]
    command += ["--baseline-records", str(tmp_path)]
    command += ["--candidate-records", str(tmp_path)]
    assert cli.main(command) == 2


# ----- the command -----
def test_baseline_prints_that_the_run_was_recorded_and_not_evaluated(cli, capsys):
    assert cli.main(["check", "--phase", "summary", "--baseline"]) == 0
    out = capsys.readouterr().out
    assert "recorded and not evaluated" in out and "elapsed:" in out


def test_each_in_job_phase_prints_its_elapsed_seconds_and_exits_one_on_failure(
    cli, table, tmp_path, capsys
):
    record = tmp_path / "record.json"
    record.write_text(
        json.dumps({"collected": [f"{SERIAL}::test_v1"], "deselected": []}),
        encoding="utf-8",
    )
    assert (
        cli.main(
            ["check", "--phase", "job", "--lane", "swarm-imm", "--record", str(record)]
        )
        == 1
    )
    out = capsys.readouterr().out
    assert "FAIL:" in out and "elapsed:" in out


def test_missing_arguments_and_unreadable_inputs_exit_two(cli, tmp_path, capsys):
    assert cli.main(["check", "--phase", "job"]) == 2
    missing = ["check", "--phase", "job", "--lane", "big", "--record"]
    assert cli.main([*missing, str(tmp_path / "none.json")]) == 2
    summary = f"check --phase summary --records {tmp_path} --commit c --run-id 1 --attempt 1 --event push"
    assert cli.main([*summary.split(), "--needs-json", "[1]"]) == 2
    capsys.readouterr()


def test_the_lint_serial_record_lists_exactly_the_tests_of_the_serial_file(tmp_path):
    """N-02: a record produced locally for the lint-serial lane holds the tests of the serial hook file."""
    import ast
    import os
    import subprocess
    import sys

    repo = Path(__file__).resolve().parents[2]
    folder = tmp_path / "ci-record-lint-serial"
    env = {k: v for k, v in os.environ.items() if not k.startswith("PYTEST_XDIST")}
    env.update({"CI_LANE": "lint-serial", "PYTHONDONTWRITEBYTECODE": "1"})
    result = subprocess.run(
        [
            sys.executable,
            "-m",
            "pytest",
            SERIAL,
            "--collect-only",
            "-qq",
            "-p",
            "no:cacheprovider",
            f"--ci-record={folder}",
        ],
        cwd=repo,
        env=env,
        capture_output=True,
        text=True,
        timeout=300,
    )
    assert result.returncode == 0, result.stdout + result.stderr
    body = json.loads((folder / "record.json").read_text(encoding="utf-8"))
    tree = ast.parse((repo / SERIAL).read_text(encoding="utf-8"))
    expected = sorted(
        f"{SERIAL}::{n.name}"
        for n in tree.body
        if isinstance(n, ast.FunctionDef) and n.name.startswith("test_")
    )
    assert body["lane"] == "lint-serial" and body["collected"] == expected and expected


@pytest.mark.parametrize("action", [None, "", "bogus", "Drop", ["drop"]], ids=repr)
def test_a_row_with_a_missing_or_unknown_action_excuses_nothing(cli, table, action):
    row = {
        "files": ["tests/swarm/test_s.py"],
        "node_ids": [IDS["tests/swarm/test_s.py"][0]],
    }
    if action is not None:
        row["action"] = action
    # the plan phase: a file in no lane
    assert any(
        "no ledger row" in p
        for p in cli.check_plan(_without_swarm(table), [row], FILES)
    )
    # the job phase: a planned file with no collected id, and a deselected id
    record = _record(_all_ids(*FILES[:2]))
    assert any(
        "no collected id" in p
        for p in cli.check_job(record, "big", table, [row], FILES)
    )
    gone = [{"id": IDS["tests/swarm/test_s.py"][0], "markers": []}]
    deselected = _record(_all_ids(*FILES[:2]), gone)
    assert any(
        "no ledger row" in p
        for p in cli.check_job(deselected, "big", table, [row], FILES)
    )


def test_every_phase_fails_on_a_malformed_ledger_row(cli, capsys, tmp_path):
    """The workflow runs `check --phase job` directly, never `ledger --validate`."""
    bad = tmp_path / "ledger.yaml"
    bad.write_text(
        json.dumps([{"files": ["tests/swarm/test_s.py"], "action": "bogus"}]),
        encoding="utf-8",
    )
    code = cli.main(["check", "--phase", "plan", "--ledger", str(bad)])
    out = capsys.readouterr().out
    assert code == 1
    assert "FAIL: ledger: row 1" in out and "bogus" in out
    good = tmp_path / "good.yaml"
    good.write_text("[]\n", encoding="utf-8")
    assert cli.main(["check", "--phase", "plan", "--ledger", str(good)]) == 0
    capsys.readouterr()


def test_the_approved_seeded_rows_print_no_pending_note(cli, capsys):
    assert cli.main(["check", "--phase", "plan"]) == 0
    out = capsys.readouterr().out
    assert "wait for their approver" not in out
    assert "check plan: ok" in out


def test_a_pending_keep_row_is_printed_as_pending(cli, capsys, tmp_path):
    ledger = tmp_path / "ledger.yaml"
    ledger.write_text(json.dumps([KEEP_IMM]), encoding="utf-8")
    cli.main(["check", "--phase", "plan", "--ledger", str(ledger)])
    out = capsys.readouterr().out
    assert "pending: 1 keep row(s) still wait for their approver" in out


# ----- the report of test files that are not in the timing record (issue 1713) -----
RECORDED = {"tests/a/test_a.py": {"seconds": 1.0, "items": 2}}


@pytest.fixture
def summary_run(cli, table, tmp_path, monkeypatch, capsys):
    """Run ``check --phase summary`` on small lane records: ``times`` is {lane: {test id: seconds}}."""
    monkeypatch.setattr(cli.lanes, "load_lanes", lambda path=None: table)
    monkeypatch.delenv("GITHUB_STEP_SUMMARY", raising=False)
    (tmp_path / "ledger.yaml").write_text(
        json.dumps([KEEP_IMM, KEEP_INV]), encoding="utf-8"
    )
    (tmp_path / "timings.json").write_text(
        json.dumps({"files": RECORDED}), encoding="utf-8"
    )

    def run(times, step_summary=None, **records):
        root = _records(tmp_path, **records)
        for lane, items in times.items():
            folder = root / LANE_ARTIFACT.get(lane, f"ci-record-{lane}")
            folder.mkdir(exist_ok=True)
            body = {
                "items": {
                    nodeid: {"setup": 0.0, "call": seconds, "teardown": 0.0}
                    for nodeid, seconds in items.items()
                }
            }
            (folder / "timing-gw0.json").write_text(json.dumps(body), encoding="utf-8")
        if step_summary is not None:
            monkeypatch.setenv("GITHUB_STEP_SUMMARY", str(step_summary))
        code = cli.main(
            [
                *"check --phase summary --commit c0ffee --run-id 77 --attempt 1".split(),
                *["--event", "push", "--needs-json", "{}", "--records", str(root)],
                *["--ledger", str(tmp_path / "ledger.yaml")],
                *["--timings", str(tmp_path / "timings.json")],
            ]
        )
        return code, capsys.readouterr().out

    return run


def _warnings(out):
    return [line for line in out.splitlines() if line.startswith("::")]


def test_a_short_unrecorded_file_is_listed_without_a_warning(summary_run, tmp_path):
    page = tmp_path / "page.md"
    page.write_text("earlier step\n", encoding="utf-8")
    code, out = summary_run({"big": {"tests/new/test_n.py::test_x": 2.5}}, page)
    assert code == 0 and _warnings(out) == []
    assert "without an entry in the timing record: 1" in out
    assert "  2.5 s  tests/new/test_n.py" in out
    text = page.read_text(encoding="utf-8")
    assert text.startswith("earlier step\n")
    assert "| 2.5 | tests/new/test_n.py |  |" in text


def test_a_slow_unrecorded_file_warns_and_does_not_fail_the_check(
    summary_run, tmp_path
):
    """Seconds of one file on two shards add up; a test that two lanes ran counts once."""
    page = tmp_path / "page.md"
    code, out = summary_run(
        {
            "big": {"tests/new/test_n.py::test_x": 40.0},
            "shard-9": {"tests/new/test_n.py::test_y": 25.0},
            "swarm-imm": {"tests/new/test_n.py::test_x": 39.0},
            "swarm-inv": {"tests/new/test_m.py::test_z": 1.0},
        },
        page,
    )
    assert code == 0 and "check summary: ok" in out
    (warning,) = _warnings(out)
    assert warning.startswith("::warning file=tests/new/test_n.py,title=")
    assert "tests/new/test_n.py took 65.0 s" in warning
    assert "docs/developer-guide/test-suite-and-ci.md" in warning
    assert out.index("65.0 s  tests/new/test_n.py") < out.index(
        "1.0 s  tests/new/test_m.py"
    )
    assert "| 65.0 | tests/new/test_n.py | over 60 s |" in page.read_text("utf-8")


def test_exactly_sixty_seconds_and_a_slow_recorded_file_do_not_warn(summary_run):
    code, out = summary_run(
        {
            "big": {
                "tests/new/test_n.py::test_x": 30.0,
                "tests/new/test_n.py::test_y": 30.0,
                "tests/a/test_a.py::test_a1": 500.0,
            }
        }
    )
    assert code == 0 and _warnings(out) == []
    assert "60.0 s  tests/new/test_n.py" in out and "  500.0 s" not in out


def test_a_fraction_of_a_millisecond_over_sixty_warns_and_float_noise_does_not(
    summary_run,
):
    # 8.3 + 24.1 + 27.6, added one by one, gives 60.00000000000001.
    noise = {f"tests/new/test_noise.py::test_{s}": s for s in (8.3, 24.1, 27.6)}
    assert 8.3 + 24.1 + 27.6 > 60.0
    code, out = summary_run({"big": {"tests/new/test_n.py::test_x": 60.0004, **noise}})
    (warning,) = _warnings(out)
    assert code == 0 and "file=tests/new/test_n.py," in warning


def test_when_every_file_is_recorded_nothing_goes_to_the_step_summary(
    summary_run, tmp_path
):
    page = tmp_path / "page.md"
    code, out = summary_run({"big": {"tests/a/test_a.py::test_a1": 5.0}}, page)
    assert code == 0 and "every test file that ran is in the timing record" in out
    assert not page.exists()


def test_a_hostile_path_cannot_forge_a_workflow_command(summary_run):
    code, out = summary_run({"big": {"tests/x\ny:error,%\r.py::test_x": 61.0}})
    assert code == 0 and not any(line.startswith("y:") for line in out.splitlines())
    (warning,) = _warnings(out)
    assert "file=tests/x%0Ay%3Aerror%2C%25%0D.py," in warning
    assert "61.0 s  tests/x%0Ay:error,%25%0D.py" in out


def test_a_path_that_is_not_utf8_is_still_reported(summary_run, tmp_path):
    page = tmp_path / "page.md"
    code, out = summary_run({"big": {"tests/new/test_\udcff.py::test_x": 61.0}}, page)
    assert code == 0 and "report skipped" not in out
    assert out.encode("utf-8")  # a lone surrogate would raise here, as on a real stdout
    assert len(_warnings(out)) == 1
    assert "tests/new/test_\\udcff.py" in page.read_text(encoding="utf-8")


def test_a_bad_timing_file_skips_the_report_and_keeps_the_check_green(summary_run):
    code, out = summary_run({"big": {"t.py::a\n::error::no": -1.0}})
    assert code == 0 and _warnings(out) == [] and "check summary: ok" in out
    (note,) = [line for line in out.splitlines() if "report skipped" in line]
    assert "timing-gw0.json" in note and "a%0A::error::no" in note


def test_a_failing_check_still_fails_and_still_reports(summary_run):
    code, out = summary_run(
        {"big": {"tests/new/test_n.py::test_x": 61.0}}, **{"swarm-inv": None}
    )
    assert code == 1 and "FAIL:" in out
    assert len(_warnings(out)) == 1


def test_a_step_summary_that_cannot_be_written_only_skips_the_report(
    summary_run, tmp_path
):
    code, out = summary_run({"big": {"tests/new/test_n.py::test_x": 2.0}}, tmp_path)
    assert code == 0 and "timing report skipped: " in out


def test_the_shipped_ledger_holds_one_keep_row_per_double_collected_swarm_id(cli):
    rows = cli.load_ledger()
    keep = [r for r in rows if r["action"] == "keep"]
    dropped = [r for r in rows if r["action"] == "drop"]
    assert len(keep) == 191 and len(dropped) == 23 and len(rows) == 214
    assert cli.validate_rows(rows) == []
    assert {tuple(r["destination"]) for r in keep} == {
        ("big", "swarm-imm"),
        ("big", "swarm-inv"),
    }
    assert all(r["owner_words"] for r in dropped)
