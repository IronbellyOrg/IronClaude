"""Static checks of ``.github/workflows/test.yml``: fail-closed aggregation, lane recording, serial file (issue 1420).

The checks are one function, ``problems``, so the same rules run on the real file (must find nothing) and
on mutated in-memory copies (the negative controls: each must find the mutation).
"""

from __future__ import annotations

import copy
import re
from pathlib import Path

import pytest
import yaml

from tests.ci_support import lanes

REPO = Path(__file__).resolve().parents[2]
TEXT = (REPO / ".github" / "workflows" / "test.yml").read_text(encoding="utf-8")

BASELINE_FLAG = "${{ inputs.baseline && '--baseline' || '' }}"
CANCELLED_GUARD = "${{ !cancelled() }}"
ORIGINAL_BRANCHES = [
    "master",
    "integration",
    "staging",
]  # the branch lists of the file before issue 1420
FORBIDDEN = re.compile(
    r"--reruns|rerunfailures|pytest-retry|pytest_retry|continue-on-error"
)
SETUP_ACTIONS = ("astral-sh/setup-uv", "actions/setup-python")


def _expand(value, values):
    """The value with ``${{ matrix.<key> }}`` replaced by ``values[key]``, in strings, lists and mappings."""
    if not values:
        return value
    if isinstance(value, str):
        for key, item in values.items():
            value = value.replace("${{ matrix." + key + " }}", item)
        return value
    if isinstance(value, list):
        return [_expand(item, values) for item in value]
    if isinstance(value, dict):
        return {key: _expand(item, values) for key, item in value.items()}
    return value


def _matrix_values(job: dict, shards: int) -> list[dict | None]:
    """One mapping per leg of a job: the swarm markers, or one index for each of the ``shards`` shard jobs."""
    matrix = (job.get("strategy") or {}).get("matrix") or {}
    if matrix.get("marker"):
        return [{"marker": marker} for marker in matrix["marker"]]
    if matrix.get("index"):
        return [{"index": str(index)} for index in range(shards)]
    return [None]


def _legs(workflow: dict, shards: int) -> list[tuple[str, list[dict]]]:
    """``(job id, steps)`` for every leg of every job; a matrix job gives one entry per marker or shard index.

    ``shards`` is the shard count of the lane table (``lanes.load_lanes()["shards"]``), never typed here."""
    legs = []
    for job_id, job in workflow["jobs"].items():
        for values in _matrix_values(job, shards):
            legs.append((job_id, _expand(job.get("steps") or [], values)))
    return legs


def _is_upload(step: dict) -> bool:
    return str(step.get("uses", "")).startswith("actions/upload-artifact")


def problems(workflow: dict, text: str, table: dict, serial: list[str]) -> list[str]:
    found: list[str] = []
    jobs = workflow["jobs"]
    legs = _legs(workflow, table["shards"])

    # fail-closed aggregation
    if (
        jobs["test"].get("name") != "Test on Python 3.10"
        or jobs["test-summary"].get("name") != "Test Summary"
    ):
        found.append(
            'the display names "Test on Python 3.10" and "Test Summary" changed'
        )
    aggregators = {
        name: job
        for name, job in jobs.items()
        if job.get("needs") and "always()" in str(job.get("if", ""))
    }
    if "test-summary" not in aggregators:
        found.append("test-summary is not an aggregator job (needs plus if: always())")
    if "test" not in aggregators:
        found.append(
            "the gate job test is not an aggregator job (needs plus if: always())"
        )
    for name, job in aggregators.items():
        condition = " ".join(str(step.get("if", "")) for step in job.get("steps") or [])
        for word in ("failure", "cancelled", "skipped"):
            if f"'{word}'" not in condition:
                found.append(f"aggregator {name} does not fail on {word}")
        if not any(
            str(step.get("run", "")).strip() == "exit 1"
            for step in job.get("steps") or []
        ):
            found.append(f"aggregator {name} has no `exit 1` step")
    if "test-summary" in aggregators:
        # the summary lists every other job, the planner and the shards too; only the gate, which
        # runs beside it and has no need of its own that the summary lacks, is left out
        unlisted = sorted(
            set(jobs)
            - {"test-summary", "test"}
            - set(aggregators["test-summary"]["needs"])
        )
        if unlisted:
            found.append(
                f"test-summary does not list the per-push job(s) {unlisted} in needs"
            )
        downloads = [
            s
            for s in aggregators["test-summary"].get("steps") or []
            if str(s.get("uses", "")).startswith("actions/download-artifact")
        ]
        if not downloads or any(
            (s.get("with") or {}).get("merge-multiple") for s in downloads
        ):
            found.append("the summary job must download the records without merging")

    # the planner and the gate of the split job graph
    plan_steps = (jobs.get("plan") or {}).get("steps") or []
    plan_check = [
        s for s in plan_steps if "check --phase plan" in str(s.get("run", ""))
    ]
    if not plan_check:
        found.append("the job plan has no step that runs check --phase plan")
    if any("partition" in str(s.get("run", "")) for s in plan_check):
        found.append("the plan check and the partition share a step in the job plan")
    if not any(
        "ci_selection.py partition" in str(s.get("run", "")) for s in plan_steps
    ):
        found.append("the job plan has no step that runs partition")
    for job_id, steps in legs:
        for step in steps:
            for command in re.findall(
                r"^.*ci_selection\.py partition\b.*$", str(step.get("run", "")), re.M
            ):
                if "--shards" in command:
                    found.append(
                        f"a partition call of job {job_id} passes a shard option: {command.strip()}"
                    )
    gate = (jobs.get("test") or {}).get("steps") or []
    if any("pytest" in str(s.get("run", "")) for s in gate):
        found.append("the gate job test runs pytest")
    if not any(
        "record.json" in str(s.get("run", ""))
        and "needs.plan.outputs.shards" in str((s.get("env") or {}).values())
        for s in gate
    ):
        found.append(
            "the gate job test does not count the shard records against the planner's shard count"
        )
    if not any(
        (s.get("with") or {}).get("pattern") == "ci-record-shard-*"
        and not (s.get("with") or {}).get("merge-multiple")
        for s in gate
        if str(s.get("uses", "")).startswith("actions/download-artifact")
    ):
        found.append(
            "the gate job test does not download the shard records without merging"
        )

    # the serial file
    parallel_re = re.compile(r"\s(?:-n|--numprocesses)(?:\s|=)")
    serial_runs = []
    for job_id, steps in legs:
        for step in steps:
            for command in re.findall(
                r"^\s*pytest\b.*$", str(step.get("run", "")), re.M
            ):
                for path in serial:
                    if (
                        parallel_re.search(command)
                        and f"--ignore={path}" not in command
                    ):
                        found.append(
                            f"a parallel pytest command in job {job_id} lacks --ignore={path}"
                        )
                    if path in command and f"--ignore={path}" not in command:
                        serial_runs.append((job_id, command))
    if not serial_runs:
        found.append("no step runs the serial-only file")
    for job_id, command in serial_runs:
        if job_id != "lint" or parallel_re.search(command):
            found.append(
                f"the serial-only file must run in the lint job without -n, found in {job_id}: {command.strip()}"
            )

    # no retries
    for match in FORBIDDEN.finditer(text):
        found.append(f"the workflow contains {match.group(0)!r}")

    # lanes and artifacts
    uploads = [step for _, steps in legs for step in steps if _is_upload(step)]
    names = [(step.get("with") or {}).get("name") for step in uploads]
    if len(set(names)) != len(names):
        found.append(
            f"two upload steps share an artifact name: {sorted(map(str, names))}"
        )
    expected = sorted(lane["artifact"] for lane in table["lanes"])
    if sorted(map(str, names)) != expected:
        found.append(
            f"upload artifact names {sorted(map(str, names))} differ from the lane table {expected}"
        )
    lane_vars = sorted(
        str((step.get("env") or {})["CI_LANE"])
        for _, steps in legs
        for step in steps
        if "CI_LANE" in (step.get("env") or {})
    )
    if lane_vars != sorted(lane["name"] for lane in table["lanes"]):
        found.append(
            f"the CI_LANE values {lane_vars} differ from the lanes of the lane table"
        )
    for step in uploads:
        options = step.get("with") or {}
        if step.get("if") != CANCELLED_GUARD:
            found.append(
                f"upload step {options.get('name')} lacks if: {CANCELLED_GUARD}"
            )
        if options.get("if-no-files-found") != "error":
            found.append(
                f"upload step {options.get('name')} lacks if-no-files-found: error"
            )
        if options.get("overwrite") is not True:
            found.append(f"upload step {options.get('name')} lacks overwrite: true")
        path = str(options.get("path", ""))
        if "${{ runner.temp }}" not in path or "$RUNNER_TEMP" in path:
            found.append(
                f"upload step {options.get('name')} must use ${{{{ runner.temp }}}} in its path, not a shell variable"
            )

    # the check steps
    checks = [
        (job_id, step)
        for job_id, steps in legs
        for step in steps
        if "scripts/ci_selection.py check" in str(step.get("run", ""))
    ]
    for job_id, step in checks:
        if not str(step["run"]).rstrip().endswith(BASELINE_FLAG):
            found.append(
                f"a check step of job {job_id} does not end with the --baseline conditional"
            )
    job_checks = [step for _, step in checks if "--phase job" in step["run"]]
    for lane in table["lanes"]:
        if not any(
            f"--lane {lane['name']} " in step["run"]
            and step.get("if") == CANCELLED_GUARD
            for step in job_checks
        ):
            found.append(
                f"no check --phase job step guarded by {CANCELLED_GUARD} for lane {lane['name']}"
            )
    if not any("--phase summary" in step["run"] for _, step in checks):
        found.append("no check --phase summary step")
    for job_id, steps in legs:
        first = next(
            (
                i
                for i, step in enumerate(steps)
                if "scripts/ci_selection.py" in str(step.get("run", ""))
            ),
            None,
        )
        if first is not None and not any(
            str(step.get("uses", "")).startswith(SETUP_ACTIONS)
            for step in steps[:first]
        ):
            found.append(
                f"job {job_id} runs scripts/ci_selection.py with no uv or Python setup step before it"
            )

    # triggers
    triggers = workflow[True]  # the key `on` parses as True
    if set(triggers) != {"push", "pull_request", "workflow_dispatch"}:
        found.append(f"the triggers changed: {sorted(triggers)}")
    for event in ("push", "pull_request"):
        if (triggers.get(event) or {}).get("branches") != ORIGINAL_BRANCHES:
            found.append(f"the {event} branch list changed")
    baseline = ((triggers.get("workflow_dispatch") or {}).get("inputs") or {}).get(
        "baseline"
    ) or {}
    if baseline.get("type") != "boolean" or baseline.get("default") is not False:
        found.append(
            "workflow_dispatch has no boolean input `baseline` with default false"
        )
    return found


@pytest.fixture
def workflow():
    return copy.deepcopy(yaml.safe_load(TEXT))


@pytest.fixture(scope="module")
def table():
    return lanes.load_lanes()


@pytest.fixture(scope="module")
def serial():
    return lanes.exclusions("serial-only")


def run_rules(workflow, table, serial):
    return problems(workflow, TEXT, table, serial)


def steps_of(workflow, job_id):
    return workflow["jobs"][job_id]["steps"]


def test_the_edited_workflow_passes_every_rule(workflow, table, serial):
    assert run_rules(workflow, table, serial) == []


def test_the_rules_see_one_lane_and_upload_per_shard_and_three_more_lanes(
    workflow, table
):
    count = table["shards"]  # read from the lane table, never typed here
    legs = _legs(workflow, count)
    assert len(table["lanes"]) == count + 3
    assert (
        sum(1 for _, steps in legs for step in steps if _is_upload(step)) == count + 3
    )
    assert (
        sum(
            1
            for _, steps in legs
            for step in steps
            if "scripts/ci_selection.py check" in str(step.get("run", ""))
        )
        == count + 5
    )  # one per shard, the two swarm legs, the serial lane, the summary and the plan check


def test_negative_control_dropping_skipped_from_the_condition_is_found(
    workflow, table, serial
):
    for step in steps_of(workflow, "test-summary"):
        if "if" in step:
            step["if"] = step["if"].replace(
                " || contains(needs.*.result, 'skipped')", ""
            )
    assert any(
        "does not fail on skipped" in p for p in run_rules(workflow, table, serial)
    )


def test_negative_control_two_legs_sharing_an_artifact_name_are_found(
    workflow, table, serial
):
    for step in steps_of(workflow, "swarm-marker-matrix"):
        if _is_upload(step):
            step["with"]["name"] = "ci-record-swarm-imm"
    assert any(
        "share an artifact name" in p for p in run_rules(workflow, table, serial)
    )


def test_negative_control_a_summary_job_without_its_setup_step_is_found(
    workflow, table, serial
):
    steps = steps_of(workflow, "test-summary")
    steps[:] = [
        step
        for step in steps
        if not str(step.get("uses", "")).startswith("astral-sh/setup-uv")
    ]
    assert any(
        "job test-summary runs scripts/ci_selection.py with no uv or Python setup step"
        in p
        for p in run_rules(workflow, table, serial)
    )


def test_negative_control_deleting_the_serial_lane_check_is_found(
    workflow, table, serial
):
    steps = steps_of(workflow, "lint")
    steps[:] = [
        step for step in steps if "--lane lint-serial" not in str(step.get("run", ""))
    ]
    assert any("for lane lint-serial" in p for p in run_rules(workflow, table, serial))


def test_negative_control_a_parallel_command_without_the_ignore_is_found(
    workflow, table, serial
):
    for step in steps_of(workflow, "shard"):
        if "-n auto" in str(step.get("run", "")):
            step["run"] = step["run"].replace(
                "--ignore=tests/cli/test_verify_sync_hooks.py", ""
            )
    assert any(
        "lacks --ignore=tests/cli/test_verify_sync_hooks.py" in p
        for p in run_rules(workflow, table, serial)
    )


def test_negative_control_the_serial_command_with_a_worker_flag_is_found(
    workflow, table, serial
):
    for step in steps_of(workflow, "lint"):
        if "test_verify_sync_hooks.py" in str(step.get("run", "")):
            step["run"] = step["run"].replace("pytest -v", "pytest -n 2 -v")
    assert any("without -n" in p for p in run_rules(workflow, table, serial))


def test_negative_control_a_check_step_without_the_baseline_conditional_is_found(
    workflow, table, serial
):
    for step in steps_of(workflow, "shard"):
        if "scripts/ci_selection.py check" in str(step.get("run", "")):
            step["run"] = step["run"].replace(BASELINE_FLAG, "")
    assert any(
        "does not end with the --baseline conditional" in p
        for p in run_rules(workflow, table, serial)
    )


def test_negative_control_a_plan_check_step_without_the_baseline_conditional_is_found(
    workflow, table, serial
):
    for step in steps_of(workflow, "plan"):
        if "check --phase plan" in str(step.get("run", "")):
            step["run"] = step["run"].replace(BASELINE_FLAG, "")
    assert any(
        "a check step of job plan does not end with the --baseline conditional" in p
        for p in run_rules(workflow, table, serial)
    )


def test_negative_control_an_upload_step_that_loses_overwrite_is_found(
    workflow, table, serial
):
    for step in steps_of(workflow, "shard"):
        if _is_upload(step):
            del step["with"]["overwrite"]
    assert any("lacks overwrite: true" in p for p in run_rules(workflow, table, serial))


def test_negative_control_an_upload_path_with_a_shell_variable_is_found(
    workflow, table, serial
):
    for step in steps_of(workflow, "shard"):
        if _is_upload(step):
            step["with"]["path"] = "$RUNNER_TEMP/ci-record"
    assert any("not a shell variable" in p for p in run_rules(workflow, table, serial))


def test_negative_control_a_job_missing_from_the_summary_needs_is_found(
    workflow, table, serial
):
    workflow["jobs"]["test-summary"]["needs"].remove("doctor-check")
    assert any("doctor-check" in p for p in run_rules(workflow, table, serial))


@pytest.mark.parametrize("job", ["plan", "shard", "test"])
def test_negative_control_a_summary_that_omits_a_split_graph_job_is_found(
    workflow, table, serial, job
):
    needs = workflow["jobs"]["test-summary"]["needs"]
    if job == "test":  # the gate runs beside the summary (M-02)
        assert job not in needs
        assert not any(
            "test-summary does not list" in p
            for p in run_rules(workflow, table, serial)
        )
        return
    needs.remove(job)
    assert any(
        "test-summary does not list" in p and job in p
        for p in run_rules(workflow, table, serial)
    )


def test_negative_control_a_gate_without_the_skipped_word_is_found(
    workflow, table, serial
):
    for step in steps_of(workflow, "test"):
        if "if" in step:
            step["if"] = step["if"].replace(
                " || contains(needs.*.result, 'skipped')", ""
            )
    assert any(
        "aggregator test does not fail on skipped" in p
        for p in run_rules(workflow, table, serial)
    )


def test_negative_control_a_gate_that_is_not_an_aggregator_is_found(
    workflow, table, serial
):
    workflow["jobs"]["test"]["if"] = "${{ success() }}"
    assert any(
        "the gate job test is not an aggregator" in p
        for p in run_rules(workflow, table, serial)
    )


def test_negative_control_a_gate_that_does_not_count_the_shard_records_is_found(
    workflow, table, serial
):
    steps = steps_of(workflow, "test")
    steps[:] = [step for step in steps if "record.json" not in str(step.get("run", ""))]
    assert any(
        "does not count the shard records" in p
        for p in run_rules(workflow, table, serial)
    )


def test_negative_control_a_gate_that_runs_pytest_is_found(workflow, table, serial):
    steps_of(workflow, "test").append({"name": "x", "run": "pytest tests"})
    assert any(
        "the gate job test runs pytest" in p for p in run_rules(workflow, table, serial)
    )


def test_negative_control_a_planner_that_passes_a_shard_option_is_found(
    workflow, table, serial
):
    for step in steps_of(workflow, "plan"):
        if "ci_selection.py partition" in str(step.get("run", "")):
            step["run"] = step["run"].replace(
                "ci_selection.py partition", "ci_selection.py partition --shards 5"
            )
    assert any(
        "a partition call of job plan passes a shard option" in p
        for p in run_rules(workflow, table, serial)
    )


def test_negative_control_a_shard_that_passes_a_shard_option_is_found(
    workflow, table, serial
):
    for step in steps_of(workflow, "shard"):
        if "ci_selection.py partition" in str(step.get("run", "")):
            step["run"] = step["run"].replace(
                "ci_selection.py partition", 'ci_selection.py partition --shards "$N"'
            )
    assert any(
        "a partition call of job shard passes a shard option" in p
        for p in run_rules(workflow, table, serial)
    )


def test_negative_control_a_plan_check_that_shares_a_step_with_the_partition_is_found(
    workflow, table, serial
):
    steps = steps_of(workflow, "plan")
    check = next(s for s in steps if "check --phase plan" in str(s.get("run", "")))
    part = next(
        s for s in steps if "ci_selection.py partition" in str(s.get("run", ""))
    )
    part["run"] = check["run"] + "\n" + part["run"]
    check["run"] = "echo done"
    assert any("share a step" in p for p in run_rules(workflow, table, serial))


def test_negative_control_a_planner_without_a_plan_check_or_a_partition_is_found(
    workflow, table, serial
):
    steps = steps_of(workflow, "plan")
    steps[:] = [s for s in steps if "check --phase plan" not in str(s.get("run", ""))]
    assert any(
        "has no step that runs check --phase plan" in p
        for p in run_rules(workflow, table, serial)
    )
    workflow = copy.deepcopy(yaml.safe_load(TEXT))
    steps = steps_of(workflow, "plan")
    steps[:] = [
        s for s in steps if "ci_selection.py partition" not in str(s.get("run", ""))
    ]
    assert any(
        "has no step that runs partition" in p
        for p in run_rules(workflow, table, serial)
    )


def test_negative_control_a_shard_upload_with_another_artifact_name_is_found(
    workflow, table, serial
):
    for step in steps_of(workflow, "shard"):
        if _is_upload(step):
            step["with"]["name"] = "ci-record-big"
    assert any(
        "differ from the lane table" in p for p in run_rules(workflow, table, serial)
    )


def test_negative_control_a_retry_option_is_found(workflow, table, serial):
    assert any(
        "--reruns" in p
        for p in problems(workflow, TEXT + "\n  pytest --reruns 2\n", table, serial)
    )
    assert any(
        "continue-on-error" in p
        for p in problems(
            workflow, TEXT + "\n    continue-on-error: true\n", table, serial
        )
    )


def test_negative_control_a_changed_branch_list_or_dispatch_input_is_found(
    workflow, table, serial
):
    workflow[True]["push"]["branches"].append("feature")
    assert any(
        "push branch list changed" in p for p in run_rules(workflow, table, serial)
    )
    del workflow[True]["workflow_dispatch"]["inputs"]
    assert any(
        "no boolean input `baseline`" in p for p in run_rules(workflow, table, serial)
    )
