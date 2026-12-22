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
    "approver": "an owner",
}


@pytest.fixture(scope="module")
def table():
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        return lanes.load_lanes()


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


def test_one_file_removed_from_every_lane_is_named(cli, table):
    narrowed = copy.deepcopy(table)
    big = next(lane for lane in narrowed["lanes"] if lane["name"] == "big")
    big["selection"]["paths"] = ["tests/a", "tests/b"]
    problems = cli.check_plan(narrowed, [], FILES)
    assert problems == [
        "tests/swarm/test_s.py: the test file is in no lane and no ledger row accounts for its removal"
    ]
    # the same inputs with a matching ledger row exit 0; a keep row explains no removal
    assert (
        cli.check_plan(
            narrowed, [{"files": ["tests/swarm/test_s.py"], "action": "drop"}], FILES
        )
        == []
    )
    assert (
        cli.check_plan(
            narrowed, [{"files": ["tests/swarm/test_s.py"], "action": "keep"}], FILES
        )
        == problems
    )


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
    if len(gone) > 1:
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
    assert (
        cli.check_job(
            record,
            "swarm-imm",
            table,
            [{"node_ids": [nodeid], "action": "drop"}],
            FILES,
        )
        == []
    )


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
    assert (
        cli.check_job(
            record,
            "swarm-imm",
            table,
            [{"node_ids": [nodeid], "action": "drop"}],
            FILES,
        )
        == []
    )
    assert (
        cli.check_job(
            record,
            "swarm-imm",
            table,
            [{"node_ids": [nodeid], "action": "keep"}],
            FILES,
        )
        == problems
    )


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
    folder = root / LANE_ARTIFACT[lane]
    folder.mkdir(parents=True, exist_ok=True)
    body = {
        "schema": "ci-record/1",
        "commit": commit,
        "run_id": run_id,
        "run_attempt": attempt,
        "job": LANE_JOBS[lane],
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


# ----- compare -----
def _outcome_folder(root: Path, name: str, outcomes: dict[str, str], lane="big"):
    folder = root / name / LANE_ARTIFACT[lane]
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
    return cli.check_compare(tmp_path / "base", tmp_path / "cand", narrowed, rows)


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
    assert (
        cli.main(
            [
                "check",
                "--phase",
                "job",
                "--lane",
                "big",
                "--record",
                str(tmp_path / "none.json"),
            ]
        )
        == 2
    )
    assert (
        cli.main(
            [
                "check",
                "--phase",
                "summary",
                "--records",
                str(tmp_path),
                "--commit",
                "c",
                "--run-id",
                "1",
                "--attempt",
                "1",
                "--event",
                "push",
                "--needs-json",
                "[1]",
            ]
        )
        == 2
    )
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


def test_a_row_for_one_id_does_not_excuse_a_file_that_is_in_no_lane(cli, table):
    """Plan phase: the ids of a file are unknown there, so only a row naming the whole file accounts for it."""
    narrowed = {
        **table,
        "lanes": [
            {**lane, "selection": {"paths": ["tests/a", "tests/b"]}}
            if lane["name"] == "big"
            else lane
            for lane in table["lanes"]
        ],
    }
    one_id = {"node_ids": ["tests/swarm/test_s.py::test_s_imm"], "action": "drop"}
    problems = cli.check_plan(narrowed, [one_id], FILES)
    assert len(problems) == 1 and "tests/swarm/test_s.py" in problems[0]
    whole = {"files": ["tests/swarm/test_s.py"], "action": "drop"}
    assert cli.check_plan(narrowed, [whole], FILES) == []


@pytest.mark.parametrize("action", [None, "", "bogus", "Drop", ["drop"]], ids=repr)
def test_a_row_with_a_missing_or_unknown_action_excuses_nothing(cli, table, action):
    row = {
        "files": ["tests/swarm/test_s.py"],
        "node_ids": [IDS["tests/swarm/test_s.py"][0]],
    }
    if action is not None:
        row["action"] = action
    # the plan phase: a file in no lane
    narrowed = {
        **table,
        "lanes": [
            {**lane, "selection": {"paths": ["tests/a", "tests/b"]}}
            if lane["name"] == "big"
            else lane
            for lane in table["lanes"]
        ],
    }
    assert any("no ledger row" in p for p in cli.check_plan(narrowed, [row], FILES))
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


def test_the_pending_approver_of_the_seeded_rows_is_printed_as_pending(cli, capsys):
    assert cli.main(["check", "--phase", "plan"]) == 0
    out = capsys.readouterr().out
    assert "pending: 191 keep row(s) still wait for their approver" in out
    assert "check plan: ok" in out


def test_the_shipped_ledger_holds_one_keep_row_per_double_collected_swarm_id(cli):
    rows = cli.load_ledger()
    assert len(rows) == 191 and {r["action"] for r in rows} == {"keep"}
    assert cli.validate_rows(rows) == []
    assert {tuple(r["destination"]) for r in rows} == {
        ("big", "swarm-imm"),
        ("big", "swarm-inv"),
    }
