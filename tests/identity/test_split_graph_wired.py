"""The split job graph (planner, shards, gate) is wired into the live ``test.yml`` (issue 1420).

``graph_problems`` holds the rules, so the same function runs on the real file (must find nothing) and on
mutated in-memory copies (the negative controls: each must find the mutation).
"""

from __future__ import annotations

import copy
import importlib.util
import re
import sys
from pathlib import Path

import pytest
import yaml

REPO = Path(__file__).resolve().parents[2]
LIVE = REPO / ".github" / "workflows" / "test.yml"
GATE = "Test on Python 3.10"
JOBS = {
    "plan",
    "shard",
    "test",
    "swarm-marker-matrix",
    "lint",
    "doctor-check",
    "evidence-guard",
    "test-summary",
}
SHARD_NAME = re.compile(
    r"^Test shard \$\{\{ matrix\.index \}\} of \$\{\{ needs\.plan\.outputs\.shards \}\}$"
)
CALL = re.compile(r"scripts/ci_selection\.py\s+([a-z][a-z-]*)([^)|\n]*)")


def _parser():
    spec = importlib.util.spec_from_file_location(
        "ci_selection_for_wired_graph", REPO / "scripts" / "ci_selection.py"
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


def graph_problems(workflow: dict) -> list[str]:
    """What is wrong with the split job graph of a workflow; an empty list means it is wired as designed."""
    found: list[str] = []
    jobs = workflow["jobs"]
    if set(jobs) != JOBS:
        found.append(f"the job set is {sorted(jobs)}, expected {sorted(JOBS)}")
        return found
    gates = [name for name, job in jobs.items() if job.get("name") == GATE]
    if gates != ["test"]:
        found.append(f"the jobs named {GATE!r} are {gates}, expected only `test`")
    gate = jobs["test"]
    if any("pytest" in str(step.get("run", "")) for step in gate.get("steps") or []):
        found.append("the gate job runs pytest")
    if gate.get("needs") != ["plan", "shard"] or gate.get("if") != "always()":
        found.append("the gate job must need [plan, shard] and run with if: always()")
    condition = " ".join(str(step.get("if", "")) for step in gate.get("steps") or [])
    for word in ("failure", "cancelled", "skipped"):
        if f"'{word}'" not in condition:
            found.append(f"the gate job does not fail on {word}")
    if any(
        str(step.get("uses", "")).startswith("actions/checkout")
        for step in gate.get("steps") or []
    ):
        found.append("the gate job checks out the code")
    for name in ("plan", "test-summary"):
        sparse = [
            str((step.get("with") or {}).get("sparse-checkout", "")).split()
            for step in jobs[name].get("steps") or []
            if str(step.get("uses", "")).startswith("actions/checkout")
        ]
        if sparse != [["tests", "scripts"]]:
            found.append(f"the job {name} must check out only tests and scripts")
    if not any(
        "record per expected shard" in str(step.get("name", ""))
        for step in gate.get("steps") or []
    ):
        found.append("the gate job has no step that requires a record per shard")
    if jobs["test-summary"].get("name") != "Test Summary":
        found.append("the summary job is not named Test Summary")
    if set(jobs["test-summary"].get("needs") or []) != JOBS - {"test-summary", "test"}:
        found.append("the summary job does not need every job but the gate")
    if set(jobs["plan"].get("outputs") or {}) != {"shards", "hash", "indexes"}:
        found.append("the planner must output exactly shards, hash and indexes")
    shard = jobs["shard"]
    if not SHARD_NAME.match(str(shard.get("name", ""))):
        found.append(
            f"the shard job name {shard.get('name')!r} is not Test shard N of K"
        )
    steps = shard.get("steps") or []
    text = _runs({"jobs": {"shard": shard}})
    if "ci_selection.py partition" not in text or "--index" not in text:
        found.append("a shard does not recompute its files with partition --index")
    if not any("PLAN_HASH" in (step.get("env") or {}) for step in steps):
        found.append("no shard step compares the planner's hash")
    run_steps = [step for step in steps if "CI_LANE" in (step.get("env") or {})]
    if len(run_steps) != 1 or set(run_steps[0]["env"]) != {"CI_LANE", "CI_SHARD"}:
        found.append("the shard run step must set exactly CI_LANE and CI_SHARD")
    elif "--ci-record" not in run_steps[0].get("run", ""):
        found.append("the shard run step does not record with --ci-record")
    elif "--dist worksteal" not in run_steps[0].get("run", ""):
        found.append("the shard run step does not run with --dist worksteal")
    if "check --phase job" not in text:
        found.append("a shard does not run check --phase job")
    return found


@pytest.fixture
def live():
    return yaml.safe_load(LIVE.read_text(encoding="utf-8"))


def test_the_live_workflow_holds_the_planner_the_shards_and_the_gate(live):
    assert graph_problems(live) == []


def test_the_gate_is_the_only_job_with_the_display_name_and_runs_no_pytest(live):
    named = [name for name, job in live["jobs"].items() if job.get("name") == GATE]
    assert named == ["test"]
    assert "pytest" not in _runs({"jobs": {"test": live["jobs"]["test"]}})
    assert live["jobs"]["test"]["needs"] == ["plan", "shard"]
    assert live["jobs"]["test"]["if"] == "always()"


def test_the_planner_outputs_and_the_summary_names(live):
    assert set(live["jobs"]["plan"]["outputs"]) == {"shards", "hash", "indexes"}
    assert live["jobs"]["test-summary"]["name"] == "Test Summary"
    assert set(live["jobs"]["test-summary"]["needs"]) == JOBS - {
        "test-summary",
        "test",
    }


def test_a_shard_recomputes_its_files_compares_the_hash_and_records(live):
    steps = live["jobs"]["shard"]["steps"]
    text = _runs({"jobs": {"shard": live["jobs"]["shard"]}})
    assert "ci_selection.py partition" in text and "--index" in text
    assert any("PLAN_HASH" in (step.get("env") or {}) for step in steps)
    run_step = next(step for step in steps if "CI_LANE" in (step.get("env") or {}))
    assert set(run_step["env"]) == {"CI_LANE", "CI_SHARD"}
    assert "--ci-record" in run_step["run"]
    assert "check --phase job" in text


def test_every_call_of_the_selection_script_uses_what_the_parser_defines(live):
    parser = _parser()
    subparsers = next(a for a in parser._actions if a.dest == "command").choices
    calls = CALL.findall(_runs(live))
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


def test_no_shard_count_is_typed_in_the_workflow_and_partition_takes_no_shard_option():
    text = LIVE.read_text(encoding="utf-8")
    assert "SHARDS" not in text and "--shards" not in text
    calls = [name for name, _ in CALL.findall(text) if name == "partition"]
    assert len(calls) >= 2  # the planner and the shard
    workflow = yaml.safe_load(text)
    assert (
        workflow["jobs"]["shard"]["strategy"]["matrix"]["index"]
        == "${{ fromJSON(needs.plan.outputs.indexes) }}"
    )


def test_negative_control_a_shard_job_that_no_longer_matches_the_name_pattern_is_found(
    live,
):
    renamed = copy.deepcopy(live)
    renamed["jobs"]["shard"]["name"] = "Run shard ${{ matrix.index }}"
    assert any("is not Test shard N of K" in p for p in graph_problems(renamed))


def test_negative_control_a_gate_that_runs_pytest_is_found(live):
    gate = copy.deepcopy(live)
    gate["jobs"]["test"]["steps"].append({"name": "x", "run": "pytest tests"})
    assert any("the gate job runs pytest" in p for p in graph_problems(gate))


def test_negative_control_a_second_job_with_the_gate_name_or_a_lost_job_is_found(live):
    second = copy.deepcopy(live)
    second["jobs"]["shard"]["name"] = GATE
    assert any("expected only `test`" in p for p in graph_problems(second))
    lost = copy.deepcopy(live)
    del lost["jobs"]["plan"]
    assert any("the job set is" in p for p in graph_problems(lost))


def test_negative_control_a_shard_run_without_worksteal_is_found(live):
    plain = copy.deepcopy(live)
    step = next(
        step
        for step in plain["jobs"]["shard"]["steps"]
        if "CI_LANE" in (step.get("env") or {})
    )
    step["run"] = step["run"].replace("--dist worksteal ", "")
    assert graph_problems(plain) == [
        "the shard run step does not run with --dist worksteal"
    ]


def test_negative_control_a_gate_checkout_or_a_full_summary_checkout_is_found(live):
    changed = copy.deepcopy(live)
    changed["jobs"]["test"]["steps"].insert(0, {"uses": "actions/checkout@v4"})
    for step in changed["jobs"]["test-summary"]["steps"]:
        if "checkout" in str(step.get("uses", "")):
            del step["with"]
    assert graph_problems(changed) == [
        "the gate job checks out the code",
        "the job test-summary must check out only tests and scripts",
    ]
