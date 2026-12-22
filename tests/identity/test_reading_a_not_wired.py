"""The split job graph ("Reading A") exists only as a draft and is not wired into the live workflow (issue 1420)."""

from __future__ import annotations

import copy
import importlib.util
import re
import sys
from pathlib import Path

import pytest
import yaml

REPO = Path(__file__).resolve().parents[2]
DRAFT = REPO / "tests" / "ci_support" / "drafts" / "reading-a-test.yml.draft"
LIVE = REPO / ".github" / "workflows" / "test.yml"
GATE = "Test on Python 3.10"
CALL = re.compile(r"scripts/ci_selection\.py\s+([a-z][a-z-]*)([^)|\n]*)")


def _parser():
    spec = importlib.util.spec_from_file_location(
        "ci_selection_for_draft", REPO / "scripts" / "ci_selection.py"
    )
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module.build_parser()


def _runs(workflow: dict) -> str:
    return "\n".join(
        str(step.get("run", ""))
        for job in workflow["jobs"].values()
        for step in job.get("steps") or []
    )


def wired_problems(workflow: dict) -> list[str]:
    """What shows that the split job graph is wired into a live workflow; an empty list means it is not."""
    found = []
    jobs = workflow["jobs"]
    gates = [
        name
        for name, job in jobs.items()
        if job.get("name") == GATE and "pytest" in _runs({"jobs": {name: job}})
    ]
    if len(gates) != 1:
        found.append(
            f"{len(gates)} jobs named {GATE!r} run pytest; expected exactly one"
        )
    for name, job in jobs.items():
        label = str(job.get("name", ""))
        if re.match(r"Test shard\b", label) or name == "shard":
            found.append(f"job {name} is a shard job")
        if name == "plan" or label.lower().startswith("plan"):
            found.append(f"job {name} is a plan job")
    return found


@pytest.fixture
def live():
    return yaml.safe_load(LIVE.read_text(encoding="utf-8"))


@pytest.fixture(scope="module")
def draft():
    return yaml.safe_load(DRAFT.read_text(encoding="utf-8"))


def test_the_draft_is_a_file_outside_the_workflow_folder():
    assert DRAFT.is_file()
    assert DRAFT.name.endswith(".draft")
    assert REPO / ".github" / "workflows" not in DRAFT.parents
    folder = REPO / ".github" / "workflows"
    assert not [p.name for p in folder.iterdir() if "reading-a" in p.name]


def test_the_draft_parses_and_keeps_the_two_display_names(draft):
    jobs = draft["jobs"]
    assert set(jobs) == {"plan", "shard", "test", "test-summary"}
    assert jobs["test"]["name"] == GATE
    assert jobs["test-summary"]["name"] == "Test Summary"
    assert jobs["shard"]["name"].startswith("Test shard ")


def test_the_gate_job_needs_the_planner_and_the_shards_and_fails_closed(draft):
    gate = draft["jobs"]["test"]
    assert gate["needs"] == ["plan", "shard"]
    assert gate["if"] == "always()"
    condition = " ".join(str(step.get("if", "")) for step in gate["steps"])
    for word in ("failure", "cancelled", "skipped"):
        assert f"'{word}'" in condition
    assert any(
        "one complete record per expected shard" in step.get("name", "")
        for step in gate["steps"]
    )


def test_the_summary_job_needs_all_jobs(draft):
    assert set(draft["jobs"]["test-summary"]["needs"]) == {
        "plan",
        "shard",
        "test",
        "swarm-marker-matrix",
        "lint",
        "doctor-check",
    }


def test_the_planner_emits_only_the_count_the_hash_and_the_count_as_a_list(draft):
    assert set(draft["jobs"]["plan"]["outputs"]) == {"shards", "hash", "indexes"}


def test_a_shard_recomputes_its_files_compares_the_hash_and_records(draft):
    steps = draft["jobs"]["shard"]["steps"]
    text = _runs(draft)
    assert "partition --shards" in text and "--index" in text
    assert any("PLAN_HASH" in (step.get("env") or {}) for step in steps), (
        "no step compares the planner's hash"
    )
    run_step = next(step for step in steps if "CI_LANE" in (step.get("env") or {}))
    assert set(run_step["env"]) == {"CI_LANE", "CI_SHARD"}
    assert "--ci-record" in run_step["run"]
    assert "check --phase job" in text


def test_the_draft_uses_only_subcommands_and_flags_that_exist(draft):
    parser = _parser()
    subparsers = next(a for a in parser._actions if a.dest == "command").choices
    calls = CALL.findall(_runs(draft))
    assert calls
    for name, rest in calls:
        assert name in subparsers, f"unknown subcommand {name}"
        known = {
            option
            for action in subparsers[name]._actions
            for option in action.option_strings
        }
        for flag in re.findall(r"(?<![\w-])--[a-z][a-z-]*", rest):
            assert flag in known, f"{name} has no flag {flag}"
        phase = re.search(r"--phase\s+(\w+)", rest)
        if phase:
            choices = next(
                a for a in subparsers[name]._actions if a.dest == "phase"
            ).choices
            assert phase.group(1) in choices


def test_the_live_workflow_is_not_wired_to_the_split_graph(live):
    assert wired_problems(live) == []
    text = LIVE.read_text(encoding="utf-8")
    assert "CI_SHARD" not in text
    assert "ci_selection.py partition" not in text
    assert [name for name, job in live["jobs"].items() if job.get("name") == GATE] == [
        "test"
    ]


def test_negative_control_an_added_shard_or_plan_job_is_found(live):
    with_shard = copy.deepcopy(live)
    with_shard["jobs"]["shard"] = {
        "name": "Test shard 1 of 5",
        "steps": [{"run": "pytest"}],
    }
    assert any("shard job" in p for p in wired_problems(with_shard))
    with_plan = copy.deepcopy(live)
    with_plan["jobs"]["plan"] = {"name": "Plan the shards", "steps": []}
    assert any("plan job" in p for p in wired_problems(with_plan))


def test_negative_control_a_gate_that_no_longer_runs_pytest_is_found(live):
    gate = copy.deepcopy(live)
    for step in gate["jobs"]["test"]["steps"]:
        step["run"] = str(step.get("run", "")).replace("pytest", "echo")
    assert any(GATE in p for p in wired_problems(gate))
