"""The manual-only trial workflow ``.github/workflows/ci-trial.yml`` (issue 1420)."""

from __future__ import annotations

import copy
import os
import re
import stat
import subprocess
from pathlib import Path

import pytest
import yaml

REPO = Path(__file__).resolve().parents[2]
TRIAL = yaml.safe_load(
    (REPO / ".github" / "workflows" / "ci-trial.yml").read_text(encoding="utf-8")
)
TEST = yaml.safe_load(
    (REPO / ".github" / "workflows" / "test.yml").read_text(encoding="utf-8")
)
SERIAL = "tests/cli/test_verify_sync_hooks.py"
MIRROR_STEPS = 4  # checkout, uv and Python, install, mirror sync
MIN_XARGS_BUFFER = 1_000_000


def mirror_problems(trial: dict, test: dict) -> list[str]:
    """Install and mirror steps of the trial job that differ from the first four steps of the `shard` job."""
    trial_steps = trial["jobs"]["trial"]["steps"][:MIRROR_STEPS]
    test_steps = test["jobs"]["shard"]["steps"][:MIRROR_STEPS]
    return [
        f"step {i + 1} differs: {a!r} != {b!r}"
        for i, (a, b) in enumerate(zip(trial_steps, test_steps, strict=True))
        if a != b
    ]


def run_step(workflow: dict) -> dict:
    return next(
        step
        for step in workflow["jobs"]["trial"]["steps"]
        if "CI_LANE" in (step.get("env") or {})
    )


def test_the_trigger_is_workflow_dispatch_only_with_three_inputs_and_no_branch_lists():
    triggers = TRIAL[True]  # the key `on` parses as True
    assert set(triggers) == {"workflow_dispatch"}
    assert set(triggers["workflow_dispatch"]["inputs"]) == {
        "strategy",
        "arm",
        "manifest",
    }
    assert "branches" not in yaml.safe_dump(TRIAL)
    assert TRIAL["name"] == "CI trial"
    assert list(TRIAL["jobs"]) == ["trial"]


def test_every_input_has_a_default_so_the_plain_staging_proof_command_works():
    """`gh workflow run "CI trial" --ref <branch>` (branch-protection.md, row P3) passes no input."""
    inputs = TRIAL[True]["workflow_dispatch"]["inputs"]
    for name, spec in inputs.items():
        assert spec.get("default"), f"input {name} has no default"
        assert spec.get("required") is not True, f"input {name} is required"
    assert (REPO / inputs["manifest"]["default"]).is_file()
    assert inputs["strategy"]["default"] in inputs["strategy"]["options"]
    assert inputs["arm"]["default"] in inputs["arm"]["options"]


def test_the_install_and_mirror_steps_equal_those_of_the_shard_job():
    assert mirror_problems(TRIAL, TEST) == []
    assert len(TRIAL["jobs"]["trial"]["steps"][:MIRROR_STEPS]) == MIRROR_STEPS


def test_negative_control_an_edited_install_step_is_found():
    edited = copy.deepcopy(TRIAL)
    install = next(
        step
        for step in edited["jobs"]["trial"]["steps"]
        if step["name"] == "Install dependencies"
    )
    install["run"] = install["run"].replace("pytest-xdist>=3.5,<4", "pytest-xdist>=3.5")
    assert mirror_problems(edited, TEST)
    sync = copy.deepcopy(TRIAL)
    sync["jobs"]["trial"]["steps"][3]["run"] = "echo skipped"
    assert mirror_problems(sync, TEST)


def test_the_pytest_step_is_one_invocation_that_reads_the_manifest_through_an_argument_file():
    run = run_step(TRIAL)["run"]
    commands = re.findall(r"^\s*pytest\b.*$", run, re.M)
    assert len(commands) == 1
    command = commands[0]
    xargs = re.search(r"xargs\b.*-s\s*(\d+)", run)
    assert re.search(r'"@\$RUNNER_TEMP/[\w.-]+"', command) or (
        xargs and int(xargs.group(1)) >= MIN_XARGS_BUFFER
    )
    assert "--ci-record" in command
    assert "-n auto" in command
    assert f"--ignore={SERIAL}" in command
    assert (
        "--maxfail" not in command
    )  # a trial runs to the end, so its record holds no not-run id


def test_the_step_drops_blank_and_hash_lines_and_the_serial_file_and_fails_on_an_empty_list():
    run = run_step(TRIAL)["run"]
    assert "'^[[:space:]]*#'" in run
    assert "'^[[:space:]]*$'" in run
    assert f"grep -v -F '{SERIAL}'" in run
    assert re.search(r'\[ ! -s "\$RUNNER_TEMP/[\w.-]+" \]', run)
    assert "exit 1" in run


def test_the_manifest_comes_through_the_environment_and_not_into_the_script_text():
    step = run_step(TRIAL)
    assert step["env"]["MANIFEST"] == "${{ inputs.manifest }}"
    assert "${{" not in step["run"]


def test_the_upload_step_follows_the_rules_of_the_test_workflow_uploads():
    upload = next(
        step
        for step in TRIAL["jobs"]["trial"]["steps"]
        if str(step.get("uses", "")).startswith("actions/upload-artifact")
    )
    assert upload["if"] == "${{ !cancelled() }}"
    assert upload["with"]["if-no-files-found"] == "error"
    assert upload["with"]["overwrite"] is True
    assert upload["with"]["path"] == "${{ runner.temp }}/ci-record"


@pytest.fixture
def trial_run(tmp_path):
    """Run the manifest step with a stand-in `pytest` that records the arguments it gets."""
    script = tmp_path / "step.sh"
    script.write_text(run_step(TRIAL)["run"], encoding="utf-8")
    bin_dir = tmp_path / "bin"
    bin_dir.mkdir()
    fake = bin_dir / "pytest"
    fake.write_text(
        '#!/bin/bash\nprintf "ARG %s\\n" "$@" > "$RUNNER_TEMP/seen.txt"\nlast="${@: -1}"\nsed "s/^/LINE /" "${last#@}" >> "$RUNNER_TEMP/seen.txt"\n',
        encoding="utf-8",
    )
    fake.chmod(fake.stat().st_mode | stat.S_IXUSR)
    work = tmp_path / "work"
    (work / "tests" / "ci_support" / "trials").mkdir(parents=True)
    temp = tmp_path / "temp"
    temp.mkdir()

    def run(manifest: str, lines: list[str] | None):
        if lines is not None:
            (work / manifest).write_text("\n".join(lines) + "\n", encoding="utf-8")
        env = {
            **os.environ,
            "MANIFEST": manifest,
            "RUNNER_TEMP": str(temp),
            "PATH": f"{bin_dir}:{os.environ['PATH']}",
        }
        done = subprocess.run(
            ["bash", "-e", "-o", "pipefail", str(script)],
            cwd=work,
            env=env,
            capture_output=True,
            text=True,
            check=False,
        )
        seen = (
            (temp / "seen.txt").read_text(encoding="utf-8").splitlines()
            if (temp / "seen.txt").exists()
            else []
        )
        return done, seen

    return run


def test_the_step_hands_pytest_every_id_whole_and_drops_comments_blanks_and_the_serial_file(
    trial_run,
):
    manifest = "tests/ci_support/trials/S-04.txt"
    done, seen = trial_run(
        manifest,
        [
            "# header, remainder pending",
            "",
            "tests/a.py::test_x[a b - c d]",
            f"{SERIAL}::test_one",
            "   ",
            "tests/b.py",
        ],
    )
    assert done.returncode == 0, done.stderr
    assert seen[-2:] == ["LINE tests/a.py::test_x[a b - c d]", "LINE tests/b.py"]
    assert not any(
        SERIAL in line for line in seen if line.startswith("LINE ")
    )  # the --ignore argument itself names it
    assert f"ARG --ignore={SERIAL}" in seen


@pytest.mark.parametrize(
    "lines", [["# only a header", "", "  "], [f"{SERIAL}::test_one"], []]
)
def test_an_empty_list_fails_before_pytest_runs(trial_run, lines):
    done, seen = trial_run("tests/ci_support/trials/S-01.txt", lines)
    assert done.returncode == 1
    assert "lists no test" in done.stdout
    assert seen == []


@pytest.mark.parametrize(
    "manifest",
    [
        "tests/test_whole_suite.py",
        "tests/ci_support/trials/../../x.txt",
        "S-01.txt",
        "tests/ci_support/trials/S-1.txt",
    ],
)
def test_a_manifest_outside_the_trial_folder_is_refused(trial_run, manifest):
    done, seen = trial_run(manifest, None)
    assert done.returncode == 1
    assert "manifest must be" in done.stdout
    assert seen == []


def test_the_staging_proof_row_names_the_manual_trial_workflow():
    row = next(
        line
        for line in (REPO / "docs" / "developer-guide" / "branch-protection.md")
        .read_text(encoding="utf-8")
        .splitlines()
        if line.startswith("| P3 |")
    )
    assert ".github/workflows/ci-trial.yml" in row
    assert (
        'gh workflow run "CI trial" --repo IronbellyOrg/IronClaude --ref <the proof head branch>'
        in row
    )
    assert "workflows with no run" in row
