"""``scripts/ci_selection.py report``: ratio arithmetic, verdicts and the budget table (issue 1420)."""

from __future__ import annotations

import json
from datetime import datetime, timedelta, timezone

import pytest

ZERO = datetime(2026, 12, 22, 10, 0, 0, tzinfo=timezone.utc)
TEST = "Test on Python 3.10"
SUMMARY = "Test Summary"


def _iso(seconds: float) -> str:
    return (ZERO + timedelta(seconds=seconds)).strftime("%Y-%m-%dT%H:%M:%SZ")


def _job(
    name: str, start: float, end: float, conclusion: str | None = "success"
) -> dict:
    job = {
        "name": name,
        "status": "completed",
        "startedAt": _iso(start),
        "completedAt": _iso(end),
        "steps": [],
    }
    if conclusion is not None:
        job["conclusion"] = conclusion
    return job


def _save(tmp_path, name: str, jobs: list[dict]) -> str:
    path = tmp_path / f"{name}.json"
    path.write_text(json.dumps({"jobs": jobs}), encoding="utf-8")
    return str(path)


def one_job(
    tmp_path, name: str, seconds: float, extra: float = 0, tail: float = 30
) -> str:
    """A run of the one-job shape: the test job, a longer neighbour when ``extra`` is set, then the summary."""
    jobs = [_job(TEST, 0, seconds), _job("Lint", 0, 90)]
    end = seconds
    if extra:
        jobs.append(_job("Swarm marker matrix (imm)", 0, extra))
        end = max(seconds, extra)
    jobs.append(_job(SUMMARY, end, end + tail))
    return _save(tmp_path, name, jobs)


def sharded(tmp_path, name: str, shards: list[float], gate: float = 400) -> str:
    """A run of the split shape: shard jobs, then a gate job with the display name of the one job."""
    jobs = [
        _job(f"Test shard {i} of {len(shards)}", 0, seconds)
        for i, seconds in enumerate(shards, 1)
    ]
    jobs.append(_job(TEST, max(shards), max(shards) + gate))
    jobs.append(_job(SUMMARY, max(shards) + gate, max(shards) + gate + 30))
    return _save(tmp_path, name, jobs)


def baseline_files(tmp_path, values: list[float]) -> list[str]:
    return [one_job(tmp_path, f"base{i}", value) for i, value in enumerate(values)]


def loaded_runs(cli, tmp_path, values: list[float], prefix: str = "c") -> list[dict]:
    """The one-job runs of these test-job times, read the way the report reads them."""
    return [
        cli.load_run(one_job(tmp_path, f"{prefix}{i}", v)) for i, v in enumerate(values)
    ]


def run(cli, capsys, *argv: str) -> tuple[int, str]:
    code = cli.main(["report", *argv])
    return code, capsys.readouterr().out


def verdict(output: str, reading: str) -> str:
    """The verdict line of one reading's section."""
    section = output.split(f"Reading {reading}")[1]
    return next(
        line.split(": ", 1)[1].split(" (")[0]
        for line in section.splitlines()
        if line.strip().startswith("verdict:")
    )


def test_the_target_is_one_fifth_of_the_baseline_median(cli, capsys, tmp_path):
    base = baseline_files(tmp_path, [1219] * 3)
    cand = [one_job(tmp_path, f"c{i}", 200) for i in range(3)]
    code, out = run(
        cli, capsys, "--baseline", *base, "--candidate", *cand, "--reading", "B"
    )
    assert code == 0
    assert "one fifth of it 243.8 s" in out
    assert "one fifth of it 249.8 s" in out  # W: the summary ends 30 s later
    assert "ratio baseline/candidate 6.09" in out
    assert verdict(out, "B") == "PASS"


def test_only_the_candidate_spread_decides_and_the_baseline_spread_is_printed(
    cli, capsys, tmp_path
):
    steady = loaded_runs(cli, tmp_path, [1219] * 3, "base")
    wide_candidate = loaded_runs(cli, tmp_path, [160, 200, 230])
    result = cli.reading_result("B", steady, wide_candidate)
    assert (result["spread"], result["baseline_spread"]) == (70, 0)
    assert result["verdict"] == "BORDERLINE"
    # a baseline spread wider than the target itself does not stop a tight pass
    base = baseline_files(tmp_path, [1000, 1219, 1440])
    cand = [one_job(tmp_path, f"t{i}", 200) for i in range(3)]
    code, out = run(
        cli, capsys, "--baseline", *base, "--candidate", *cand, "--reading", "B"
    )
    assert code == 0
    assert "baseline spread 440 s" in out
    assert verdict(out, "B") == "PASS"


@pytest.mark.parametrize(
    ("candidate", "word"),
    [
        ([200, 205, 210], "PASS"),
        ([400, 410, 420], "FAIL"),
        ([213.8, 213.8, 213.8], "PASS"),
    ],
)
def test_a_margin_at_least_the_spread_passes_and_one_at_most_minus_it_fails(
    cli, tmp_path, candidate, word
):
    base = loaded_runs(cli, tmp_path, [1219] * 3, "base")
    cand = loaded_runs(cli, tmp_path, candidate)
    assert cli.reading_result("B", base, cand)["verdict"] == word


def test_a_job_time_that_passes_with_a_total_wait_that_misses_is_not_a_pass(
    cli, capsys, tmp_path
):
    base = baseline_files(tmp_path, [1219] * 3)
    cand = [one_job(tmp_path, f"c{i}", 200, tail=100) for i in range(3)]
    result = cli.reading_result(
        "B", [cli.load_run(p) for p in base], [cli.load_run(p) for p in cand]
    )
    assert (result["time_verdict"], result["w"]["verdict"]) == ("PASS", "FAIL")
    assert result["verdict"] == "FAIL"


@pytest.mark.parametrize(("before", "after"), [(3, 2), (2, 3), (3, 1)])
def test_fewer_than_three_runs_on_either_side_is_not_demonstrated(
    cli, capsys, tmp_path, before, after
):
    base = baseline_files(tmp_path, [1219] * before)
    cand = [one_job(tmp_path, f"c{i}", 200) for i in range(after)]
    code, out = run(
        cli, capsys, "--baseline", *base, "--candidate", *cand, "--reading", "B"
    )
    assert code == 0
    assert verdict(out, "B") == "NOT DEMONSTRATED"
    assert "three-run rule" in out and "PASS" not in out


def test_a_borderline_result_after_the_extension_runs_is_not_demonstrated(
    cli, tmp_path
):
    base = loaded_runs(cli, tmp_path, [1219] * 3, "base")
    cand = loaded_runs(cli, tmp_path, [160, 200, 230])
    result = cli.reading_result("B", base, cand, extension=True)
    assert result["verdict"] == "NOT DEMONSTRATED"
    assert "extension" in result["reason"]


def test_a_missing_reading_is_not_demonstrated_and_never_passes_by_substitution(
    cli, capsys, tmp_path
):
    base = baseline_files(tmp_path, [1219, 1219, 1219])
    cand = [one_job(tmp_path, f"c{i}", 200) for i in range(3)]
    code, out = run(cli, capsys, "--baseline", *base, "--candidate", *cand)
    assert code == 0
    assert verdict(out, "B") == "PASS"
    assert verdict(out, "A") == "NOT DEMONSTRATED"
    code, out = run(cli, capsys, "--baseline", *base)
    assert (verdict(out, "A"), verdict(out, "B")) == (
        "NOT DEMONSTRATED",
        "NOT DEMONSTRATED",
    )


def test_reading_a_uses_the_longest_shard_and_never_the_gate_job(cli, tmp_path):
    base = loaded_runs(cli, tmp_path, [1219] * 3, "base")
    cand = [
        cli.load_run(sharded(tmp_path, f"s{i}", [200, 180, 210], gate=400))
        for i in range(3)
    ]
    result = cli.reading_result("A", base, cand)
    assert result["candidate_samples"] == [210, 210, 210]
    assert result["time_verdict"] == "PASS"
    assert cli.reading_result("B", base, cand)["verdict"] == "NOT DEMONSTRATED"


def test_the_time_until_all_results_runs_from_the_earliest_start_and_names_the_bounding_job(
    cli, tmp_path
):
    run_data = cli.load_run(one_job(tmp_path, "w", 240, extra=300, tail=30))
    assert run_data["W"] == 330
    assert run_data["bounding"] == "Swarm marker matrix (imm)"
    assert run_data["J"] == 240
    # a job that ends after the summary still ends the wait
    late = _save(
        tmp_path,
        "late",
        [_job(TEST, 0, 100), _job(SUMMARY, 0, 50), _job("Lint", 10, 140)],
    )
    assert cli.load_run(late)["W"] == 140
    base = loaded_runs(cli, tmp_path, [1219], "base")
    result = cli.reading_result("B", base, [run_data])
    assert result["candidate_w"] == [330]
    assert result["bounding"] == "Swarm marker matrix (imm)"
    assert result["bounding_runs"] == 1


def test_skipped_jobs_are_left_out(cli, tmp_path):
    path = _save(
        tmp_path,
        "skip",
        [_job(TEST, 0, 100), _job("Doctor", 0, 0, conclusion="skipped")],
    )
    assert cli.load_run(path)["bounding"] == TEST


def test_the_text_report_shows_samples_ratio_and_w(cli, capsys, tmp_path):
    base = baseline_files(tmp_path, [1219, 1230, 1240])
    cand = [one_job(tmp_path, f"c{i}", 200 + i) for i in range(3)]
    code, out = run(
        cli, capsys, "--baseline", *base, "--candidate", *cand, "--reading", "B"
    )
    assert code == 0
    assert "1,219 s, 1,230 s, 1,240 s" in out
    assert "candidate samples: 200 s, 201 s, 202 s" in out
    assert "time until all required results (W)" in out
    assert "Reading A" not in out


def test_json_output_carries_both_readings(cli, capsys, tmp_path):
    base = baseline_files(tmp_path, [1219])
    code, out = run(
        cli,
        capsys,
        "--json",
        "--baseline",
        *base,
        "--candidate",
        one_job(tmp_path, "c", 240),
    )
    assert code == 0
    data = json.loads(out)
    assert [r["reading"] for r in data["readings"]] == ["B", "A"]
    assert data["budget"] is None


@pytest.mark.parametrize(
    "jobs",
    [
        [_job(TEST, 0, 100), _job("Lint", 0, 50, conclusion="failure")],
        [_job("Lint", 0, 50)],
        [_job(TEST, 0, 100), _job(TEST, 0, 100)],
        [
            {
                "name": TEST,
                "conclusion": "success",
                "startedAt": _iso(0),
                "completedAt": "0001-01-01T00:00:00Z",
            }
        ],
        [
            {
                "name": TEST,
                "conclusion": "success",
                "startedAt": "yesterday",
                "completedAt": _iso(5),
            }
        ],
    ],
    ids=["failed-job", "no-test-job", "two-test-jobs", "unfinished", "bad-time"],
)
def test_a_run_file_that_cannot_be_used_exits_2(cli, capsys, tmp_path, jobs):
    bad = _save(tmp_path, "bad", jobs)
    assert cli.main(["report", "--baseline", bad]) == 2
    assert "error:" in capsys.readouterr().err


def test_unreadable_and_baseline_with_shards_exit_2(cli, capsys, tmp_path):
    assert cli.main(["report", "--baseline", str(tmp_path / "missing.json")]) == 2
    broken = tmp_path / "broken.json"
    broken.write_text("not json", encoding="utf-8")
    assert cli.main(["report", "--baseline", str(broken)]) == 2
    assert cli.main(["report", "--baseline", sharded(tmp_path, "s", [100, 100])]) == 2
    assert "baseline" in capsys.readouterr().err


def profile(**changes) -> dict:
    data = {
        "workers": 4,
        "total_worker_seconds": 3000,
        "setup_seconds": 50,
        "collection_seconds": 30,
        "strategies": {
            "S-03": {"ceiling": 300, "demonstrated": 120, "files": ["a.py"]},
            "S-04": {"ceiling": 100, "files": ["d.py"]},
        },
        "files": {"a.py": 300, "b.py": 900, "c.py": 600, "d.py": 100},
    }
    data.update(changes)
    return data


def test_the_budget_table_counts_each_number_once_and_ranks_the_remainder(cli):
    table = cli.budget_table(profile(), 1000)
    assert table["target"] == 200
    assert table["removal"] == 3000 - 4 * (200 - 50 - 30)
    assert table["ceiling_sum"] == 400
    assert table["demonstrated_sum"] == 120
    assert table["gap"] == table["removal"] - 400
    assert [item["file"] for item in table["remainder"]] == ["b.py", "c.py"]
    assert table["remainder"][1]["cumulative"] == 1500
    assert table["remainder"][0]["share_of_removal"] == pytest.approx(
        900 / table["removal"]
    )


def test_the_budget_table_needs_no_removal_when_the_target_already_fits(cli):
    table = cli.budget_table(profile(total_worker_seconds=100), 1000)
    assert table["removal"] < 0
    assert all(item["share_of_removal"] is None for item in table["remainder"])


@pytest.mark.parametrize(
    "change",
    [
        {"workers": 0},
        {"setup_seconds": "x"},
        {"strategies": []},
        {"total_worker_seconds": -1},
    ],
)
def test_a_bad_profile_is_an_input_error(cli, change):
    with pytest.raises(cli.InputError):
        cli.budget_table(profile(**change), 1000)


def test_the_report_prints_the_budget_table_from_a_profile_file(cli, capsys, tmp_path):
    saved = tmp_path / "profile.json"
    saved.write_text(json.dumps(profile()), encoding="utf-8")
    base = baseline_files(tmp_path, [1000])
    code, out = run(cli, capsys, "--baseline", *base, "--profile", str(saved))
    assert code == 0
    assert "FR-018 budget table" in out
    assert "gap (R minus the sum of ceilings)" in out
    assert "b.py" in out
