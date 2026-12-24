"""``scripts/ci_selection.py partition`` and ``timings`` (issue 1420, Task 9)."""

from __future__ import annotations

import json
import os
import re
import subprocess
import sys
from pathlib import Path

import pytest
import yaml

REPO_ROOT = Path(__file__).resolve().parents[2]
SCRIPT = REPO_ROOT / "scripts" / "ci_selection.py"

FILES = [f"tests/pkg/test_{name}.py" for name in "abcdefgh"]
SECONDS = dict(zip(FILES, [30.0, 20.0, 10.0, 9.0, 8.0, 3.0, 2.0, 1.0], strict=True))


def _run(*args: str) -> subprocess.CompletedProcess:
    return subprocess.run(
        [sys.executable, str(SCRIPT), *args],
        cwd=REPO_ROOT,
        capture_output=True,
        text=True,
        timeout=120,
    )


def _timing_folder(folder: Path, items: dict) -> Path:
    (folder / "timing-main.json").write_text(
        json.dumps({"items": items}), encoding="utf-8"
    )
    return folder


def test_two_runs_on_identical_inputs_give_the_same_assignment_and_hash(cli):
    first, totals = cli.partition(FILES, SECONDS, 3)
    second, _ = cli.partition(list(reversed(FILES)), SECONDS, 3)
    assert first == second
    assert cli.assignment_hash(first) == cli.assignment_hash(second)
    assert len(totals) == 3
    assert max(totals) - min(totals) <= max(SECONDS.values())


def test_the_union_of_all_shards_is_the_inventory_and_no_file_appears_twice(cli):
    for shards in (1, 2, 3, 5, 8):
        bins, _ = cli.partition(FILES, SECONDS, shards)
        flat = [path for b in bins for path in b]
        assert sorted(flat) == sorted(FILES) and len(flat) == len(set(flat))
        assert all(bins), "no shard is empty"


def test_more_shards_than_files_is_capped_and_no_shard_is_empty(cli):
    bins, totals = cli.partition(FILES, SECONDS, 50)
    assert len(bins) == len(FILES) == len(totals)
    assert all(len(b) == 1 for b in bins)


def test_files_that_cost_nothing_still_fill_every_shard(cli):
    """Zero is a valid cost (a file total rounds to milliseconds): a tie must not send every file to shard 0."""
    files = ["tests/a.py", "tests/b.py", "tests/c.py", "tests/d.py"]
    zero = {path: 0.0 for path in files}
    bins, totals = cli.partition(files, zero, 2)
    assert [len(b) for b in bins] == [2, 2]
    bins, _ = cli.partition(files, zero, 4)
    assert all(len(b) == 1 for b in bins)
    # a cost still decides first: the heavy file sits alone against the light ones
    mixed = {
        "tests/a.py": 10.0,
        "tests/b.py": 0.0,
        "tests/c.py": 0.0,
        "tests/d.py": 0.0,
    }
    bins, totals = cli.partition(files, mixed, 2)
    assert sorted(len(b) for b in bins) == [1, 3] and sorted(totals) == [0.0, 10.0]


def test_two_files_that_round_to_zero_seconds_land_in_two_shards(cli, tmp_path):
    """The case of the review: file totals are rounded to milliseconds, so two quick files cost 0.0 each."""
    items = {
        f"tests/{name}.py::test_x": {
            "setup": 0.0001,
            "call": 0.0001,
            "teardown": 0.0001,
            "outcome": "passed",
        }
        for name in ("a", "b")
    }
    built = cli.build_timings(_timing_folder(tmp_path, items))
    assert [entry["seconds"] for entry in built["files"].values()] == [0.0, 0.0]
    seconds = {path: entry["seconds"] for path, entry in built["files"].items()}
    bins, totals = cli.partition(sorted(seconds), seconds, 2)
    assert bins == [["tests/a.py"], ["tests/b.py"]] and totals == [0.0, 0.0]


def test_invalid_shard_counts_are_input_errors(cli):
    for bad in (0, -1):
        with pytest.raises(cli.InputError):
            cli.partition(FILES, SECONDS, bad)
    with pytest.raises(cli.InputError):
        cli.partition([], {}, 2)


def test_a_new_file_with_no_timing_lands_in_exactly_one_shard_at_the_mean(cli):
    timings = {
        "files": {path: {"seconds": s, "items": 1} for path, s in SECONDS.items()}
    }
    files = [*FILES, "tests/pkg/test_new.py"]
    seconds = cli.file_seconds(files, timings)
    assert seconds["tests/pkg/test_new.py"] == pytest.approx(
        sum(SECONDS.values()) / len(SECONDS)
    )
    bins, _ = cli.partition(files, seconds, 3)
    assert sum("tests/pkg/test_new.py" in b for b in bins) == 1


def test_a_stale_or_empty_timing_record_still_assigns_every_file(cli):
    stale = {"files": {"tests/gone/test_old.py": {"seconds": 999.0, "items": 1}}}
    for timings in ({}, {"files": {}}, stale):
        seconds = cli.file_seconds(FILES, timings)
        assert set(seconds) == set(FILES) and all(
            v == cli.DEFAULT_SECONDS for v in seconds.values()
        )
        bins, _ = cli.partition(FILES, seconds, 3)
        assert sorted(p for b in bins for p in b) == sorted(FILES)


def test_files_moved_to_a_later_trigger_lane_leave_the_per_push_assignment(cli):
    rows = [
        {
            "action": "move",
            "files": ["tests/pkg/test_a.py"],
            "destination": {"lane": "nightly", "trigger": "scheduled"},
        },
        {
            "action": "move",
            "node_ids": ["tests/pkg/test_b.py::t"],
            "destination": {"lane": "nightly", "trigger": "scheduled"},
        },
        {"action": "drop", "files": ["tests/pkg/test_c.py"]},
    ]
    assert cli.moved_files(rows) == {"tests/pkg/test_a.py"}


def test_the_command_prints_a_stable_hash_and_a_capped_count_on_the_real_inventory():
    first = _run("partition", "--shards", "4")
    second = _run("partition", "--shards", "4")
    assert first.returncode == 0 and first.stdout == second.stdout
    assert first.stdout.startswith("assignment-hash: ") and "shards: 4" in first.stdout
    total = len(_run("inventory").stdout.splitlines())
    capped = _run("partition", "--shards", "100000", "--json")
    body = json.loads(capped.stdout)
    assert body["shards"] == total and min(body["files"]) == 1
    assert "(capped from 100000)" in _run("partition", "--shards", "100000").stdout


def test_index_prints_one_shard_and_the_shards_cover_the_inventory_once():
    inventory = _run("inventory").stdout.splitlines()
    seen: list[str] = []
    for index in range(3):
        result = _run("partition", "--shards", "3", "--index", str(index))
        assert result.returncode == 0
        seen.extend(result.stdout.splitlines())
    assert sorted(seen) == sorted(inventory) and len(seen) == len(set(seen))


def _lanes_with_shards(tmp_path: Path, count: int) -> Path:
    """A copy of the real lane table with another shard count (the table's own default stays untouched)."""
    text = (REPO_ROOT / "tests" / "ci_support" / "lanes.yaml").read_text(
        encoding="utf-8"
    )
    path = tmp_path / f"lanes-{count}.yaml"
    path.write_text(
        re.sub(r"^shards: .*$", f"shards: {count}", text, flags=re.M), encoding="utf-8"
    )
    return path


def _job_record(tmp_path: Path, name: str, files: list[str]) -> Path:
    path = tmp_path / name
    path.write_text(
        json.dumps(
            {
                "collected": [f"{f}::test_x" for f in files],
                "deselected": [],
                "skipped_files": [],
                "args": {},
            }
        ),
        encoding="utf-8",
    )
    return path


def test_index_prints_exactly_the_files_that_the_job_check_plans_for_that_shard(
    tmp_path,
):
    """One function decides (``shard_bins``), so ``partition --index`` and ``check --phase job`` cannot drift."""
    lanes_file = _lanes_with_shards(tmp_path, 3)
    for index in range(3):
        printed = _run(
            "partition",
            "--shards",
            "3",
            "--index",
            str(index),
            "--lanes",
            str(lanes_file),
        ).stdout.split()
        assert len(printed) > 1
        job = ["check", "--phase", "job", "--lane", f"shard-{index}"]
        job += ["--lanes", str(lanes_file)]
        whole = _run(
            *job, "--record", str(_job_record(tmp_path, f"whole-{index}.json", printed))
        )
        assert whole.returncode == 0, whole.stdout
        short = _run(
            *job,
            "--record",
            str(_job_record(tmp_path, f"short-{index}.json", printed[1:])),
        )
        assert short.returncode == 1 and printed[0] in short.stdout
        extra = _run(
            *job,
            "--record",
            str(
                _job_record(
                    tmp_path, f"extra-{index}.json", [*printed, "tests/zz/test_zz.py"]
                )
            ),
        )
        assert extra.returncode == 1 and "tests/zz/test_zz.py" in extra.stdout


def test_the_plan_check_passes_on_the_real_tree_and_fails_for_too_many_shards(tmp_path):
    ok = _run("check", "--phase", "plan")
    assert ok.returncode == 0 and "check plan: ok" in ok.stdout
    too_many = _run(
        "check", "--phase", "plan", "--lanes", str(_lanes_with_shards(tmp_path, 3000))
    )
    assert too_many.returncode == 1
    assert "exceeds the file count" in too_many.stdout


def test_partition_without_shards_uses_the_lane_table_and_matches_the_explicit_count(
    tmp_path,
):
    real = yaml.safe_load(
        (REPO_ROOT / "tests" / "ci_support" / "lanes.yaml").read_text(encoding="utf-8")
    )["shards"]
    from_table = _run("partition")
    explicit = _run("partition", "--shards", str(real))
    assert from_table.returncode == 0 and from_table.stdout == explicit.stdout
    assert (
        _run("partition", "--json").stdout
        == _run("partition", "--shards", str(real), "--json").stdout
    )
    # an explicit count never goes through the table: a table of 5 shards and --shards 3 gives 3
    five = _lanes_with_shards(tmp_path, 5)
    assert "shards: 5" in _run("partition", "--lanes", str(five)).stdout
    assert (
        "shards: 3" in _run("partition", "--shards", "3", "--lanes", str(five)).stdout
    )


def test_partition_with_neither_an_option_nor_a_table_count_exits_two(tmp_path):
    text = (REPO_ROOT / "tests" / "ci_support" / "lanes.yaml").read_text(
        encoding="utf-8"
    )
    # no template lane, so `shards: null` is a valid table
    lanes_file = tmp_path / "lanes-null.yaml"
    lanes_file.write_text(
        re.sub(r"^shards: .*$", "shards: null", text, flags=re.M).replace(
            "selection:\n      sharded: true", "selection:\n      paths: [tests]"
        ),
        encoding="utf-8",
    )
    result = _run("partition", "--lanes", str(lanes_file))
    assert result.returncode == 2 and "--shards" in result.stderr
    assert (
        _run("partition", "--shards", "3", "--lanes", str(lanes_file)).returncode == 0
    )


def test_bad_arguments_exit_two():
    assert _run("partition", "--shards", "0").returncode == 2
    assert _run("partition", "--shards", "3", "--index", "3").returncode == 2
    assert _run("partition", "--shards", "3", "--index", "-1").returncode == 2


def test_timings_from_recorder_output_produces_a_file_partition_accepts(tmp_path):
    record = tmp_path / "rec"
    plain = subprocess.run(
        [
            sys.executable,
            "-m",
            "pytest",
            "tests/ci_support/test_lanes.py",
            "-p",
            "no:cacheprovider",
            f"--ci-record={record}",
        ],
        cwd=REPO_ROOT,
        capture_output=True,
        text=True,
        timeout=300,
        env={k: v for k, v in os.environ.items() if not k.startswith("PYTEST_XDIST")}
        | {"PYTHONDONTWRITEBYTECODE": "1"},
    )
    assert plain.returncode == 0, plain.stdout + plain.stderr
    out = tmp_path / "timings.json"
    made = _run(
        "timings",
        "--from",
        str(record),
        "--out",
        str(out),
        "--source-run",
        "https://example.invalid/run/1",
    )
    assert made.returncode == 0, made.stderr
    body = json.loads(out.read_text(encoding="utf-8"))
    assert (
        body["schema"] == "ci-timings/1"
        and body["source_run"] == "https://example.invalid/run/1"
    )
    assert "tests/ci_support/test_lanes.py" in body["files"]
    assert body["files"]["tests/ci_support/test_lanes.py"]["items"] >= 9
    accepted = _run("partition", "--shards", "3", "--timings", str(out))
    assert accepted.returncode == 0 and "assignment-hash:" in accepted.stdout


def test_timings_refuses_a_folder_without_timing_files_and_a_duplicate_id(tmp_path):
    assert (
        _run(
            "timings", "--from", str(tmp_path), "--out", str(tmp_path / "x.json")
        ).returncode
        == 2
    )
    entry = {
        "items": {
            "t.py::a": {"setup": 0.1, "call": 0.2, "teardown": 0.0, "outcome": "passed"}
        }
    }
    (tmp_path / "timing-gw0.json").write_text(json.dumps(entry), encoding="utf-8")
    (tmp_path / "timing-gw1.json").write_text(json.dumps(entry), encoding="utf-8")
    assert (
        _run(
            "timings", "--from", str(tmp_path), "--out", str(tmp_path / "x.json")
        ).returncode
        == 2
    )


def _item(setup=0.0, call=0.0, teardown=0.0) -> dict:
    return {"setup": setup, "call": call, "teardown": teardown, "outcome": "passed"}


def test_one_folder_per_lane_is_read_and_a_test_two_lanes_ran_counts_once(
    cli, tmp_path
):
    for name, items in (
        ("ci-record-shard-0", {"t.py::a": _item(call=2.0), "t.py::b": _item(call=1.0)}),
        ("ci-record-swarm-imm", {"t.py::a": _item(call=5.0)}),
    ):
        (tmp_path / name).mkdir()
        _timing_folder(tmp_path / name, items)
    body = cli.build_timings(tmp_path)
    assert body["files"]["t.py"] == {"seconds": 6.0, "items": 2}
    assert body["slow_items"]["t.py::a"]["call"] == 5.0


def test_several_runs_give_each_test_its_median_and_a_file_their_sum(
    cli, tmp_path, capsys
):
    runs = []
    for number, items in enumerate(
        (
            {"t.py::a": _item(call=2.0), "t.py::b": _item(call=1.0)},
            {"t.py::a": _item(call=30.0), "t.py::b": _item(call=5.0)},
            {"t.py::a": _item(call=3.0)},
        ),
        start=1,
    ):
        lane = tmp_path / f"run-{number}" / "ci-record-shard-0"
        lane.mkdir(parents=True)
        _timing_folder(lane, items)
        (lane / "record.json").write_text(f'{{"commit": "sha{number}"}}', "utf-8")
        runs.append(str(tmp_path / f"run-{number}"))
    later_lane = tmp_path / "run-1" / "ci-record-shard-1"
    later_lane.mkdir()
    (later_lane / "record.json").write_text('{"commit": "other"}', "utf-8")
    once, repeated = tmp_path / "once.json", tmp_path / "repeated.json"

    assert cli.main(["timings", "--from", *runs, "--out", str(once)]) == 0
    assert "from 3 runs" in capsys.readouterr().out
    flags = [arg for run in runs for arg in ("--from", run)]
    assert cli.main(["timings", *flags, "--out", str(repeated)]) == 0

    assert once.read_bytes() == repeated.read_bytes()
    body = json.loads(once.read_text(encoding="utf-8"))
    assert body["files"]["t.py"] == {"seconds": 6.0, "items": 2}
    assert body["slow_items"]["t.py::a"]["call"] == 3.0
    assert body["commit"] == "sha1"


def test_a_malformed_run_record_is_an_input_error_that_names_it(cli, tmp_path, capsys):
    _timing_folder(tmp_path, {"t.py::a": _item()})
    (tmp_path / "record.json").write_text("not json", "utf-8")
    out = tmp_path / "x.json"
    assert cli.main(["timings", "--from", str(tmp_path), "--out", str(out)]) == 2
    assert "record.json" in capsys.readouterr().err
    assert not out.exists()


def test_the_median_of_two_huge_readings_does_not_overflow(cli, tmp_path):
    runs = []
    for number in (1, 2):
        (tmp_path / f"run-{number}").mkdir()
        items = {"t.py::a": _item(call=1e308)}
        runs.append(str(_timing_folder(tmp_path / f"run-{number}", items)))
    body = cli.build_timings(runs)
    assert body["files"]["t.py"]["seconds"] == 1e308
    assert body["slow_items"]["t.py::a"]["call"] == 1e308


def test_file_seconds_too_large_to_record_are_an_input_error(cli, tmp_path, capsys):
    items = {"t.py::a": _item(call=1e308), "t.py::b": _item(call=1e308)}
    _timing_folder(tmp_path, items)
    out = tmp_path / "x.json"
    assert cli.main(["timings", "--from", str(tmp_path), "--out", str(out)]) == 2
    assert "t.py" in capsys.readouterr().err
    assert not out.exists()


def test_a_test_in_two_timing_files_of_one_lane_folder_is_refused(cli, tmp_path):
    lane = tmp_path / "ci-record-shard-0"
    lane.mkdir()
    for name in ("timing-gw0.json", "timing-gw1.json"):
        (lane / name).write_text(
            json.dumps({"items": {"t.py::a": _item()}}), encoding="utf-8"
        )
    with pytest.raises(cli.InputError, match="has timing entries in both"):
        cli.run_item_times(tmp_path)


def _bad_call(value: str) -> str:
    return '{"items": {"t.py::a": {"setup": 0, "call": %s, "teardown": 0}}}' % value


@pytest.mark.parametrize(
    "text",
    [
        "not json",
        "[1]",
        '{"items": {"t.py::a": {"setup": 0, "call": 1}}}',
        '{"items": {"t.py::a": 3}}',
        _bad_call('"x"'),
        _bad_call('"5"'),
        _bad_call("true"),
        _bad_call("-1"),
        _bad_call("NaN"),
        pytest.param(_bad_call("1" + "0" * 400), id="integer-too-large"),
        pytest.param("[" * 100_000, id="nested-too-deeply"),
        pytest.param(
            '{"items": {"t.py::a": {"setup": 1e308, "call": 1e308, "teardown": 1e308}}}',
            id="infinite-total",
        ),
    ],
)
def test_a_malformed_timing_file_is_an_input_error_that_names_it(
    cli, tmp_path, capsys, text
):
    (tmp_path / "timing-main.json").write_text(text, encoding="utf-8")
    out = tmp_path / "x.json"
    assert cli.main(["timings", "--from", str(tmp_path), "--out", str(out)]) == 2
    assert "timing-main.json" in capsys.readouterr().err
    assert not out.exists()


def test_the_slow_item_boundary_adds_the_phases_the_same_way_on_every_python(
    cli, tmp_path
):
    """0.7 + 0.2 + 0.1 is 0.9999999999999999, so the test stays below the 1 s boundary."""
    body = cli.build_timings(
        _timing_folder(tmp_path, {"t.py::a": _item(0.7, 0.2, 0.1)})
    )
    assert body["slow_items"] == {}


def test_items_at_or_above_one_second_become_slow_items(cli, tmp_path):
    items = {
        "t.py::quick": {
            "setup": 0.1,
            "call": 0.2,
            "teardown": 0.0,
            "outcome": "passed",
        },
        "t.py::slow": {"setup": 0.5, "call": 2.0, "teardown": 0.1, "outcome": "passed"},
    }
    body = cli.build_timings(_timing_folder(tmp_path, items))
    assert body["files"]["t.py"] == {"seconds": 2.9, "items": 2}
    assert list(body["slow_items"]) == ["t.py::slow"]
