"""The three steps of a job: the commands sent, the hand-over between steps and the stop rules."""

import json

import pytest
import run
from test_sandbox import GH, build, free, make_world

pytestmark = pytest.mark.usefixtures("no_workflow_copy")

PLAN = ".dev/tasks/to-do/TASK-WF-standin/unusual-plan-name.md"
PLAN_CMD = "/sc:workflow ISSUE.md --unattended --depth quick --report-dir .dev/job/1-plan"
REVIEW_1 = f"/sc:spec-panel-stoprule @{PLAN} --mode critique --unattended --report-dir .dev/job/2-review-1"
REVIEW_2 = (
    f"/sc:spec-panel-stoprule @{PLAN} --mode critique --unattended --re-review .dev/job/2-review-1/review-report.md"
    " --baseline .dev/job/2-review-1/spec/unusual-plan-name.md --report-dir .dev/job/2-review-2"
)
BUILD = "/sc:implement --unattended --report-dir .dev/job/3-build --plan-review .dev/job/{review}/review-report.md " + PLAN
TOOLS = "Bash,Read,Edit,Write,Grep,Glob,Skill,Agent,AskUserQuestion"
CONTRACT_1 = ".dev/job/2-review-1/return-contract.yaml"  # the contract of review 1


def options(tmp_path):
    """A made-up machine and the keyword arguments that make `run_job` build its job folder there."""
    world = make_world(tmp_path)
    return world, {"base": world.base, "environ": world.environ, "real_home": world.real_home, "disk_free": free(6)}


def job(tmp_path, scenario):
    """Run J1 with the fake `claude`; returns the run folder, the commands the fake received and the step records."""
    run_dir = run.run_job(
        "J1", None, "B", 1, False, workflow_commit="HEAD", scenario=scenario, runs_dir=tmp_path / "runs",
        build_options=options(tmp_path)[1],
    )  # fmt: skip
    log = (run_dir / "standin-claude.log").read_text().splitlines()
    return run_dir, [json.loads(line)["prompt"] for line in log], json.loads((run_dir / "run.json").read_text())["steps"]


def after_each_step(tmp_path, monkeypatch, shell):
    """Make the fake `claude` run `shell` in the job repository after every step that ends well."""
    wrapper = tmp_path / "claude-then-change"
    wrapper.write_text(f'#!/bin/sh\n"{run.STANDIN}" "$@" || exit $?\n{shell}\n')
    wrapper.chmod(0o755)
    monkeypatch.setattr(run, "STANDIN", wrapper)


def test_a_clean_job_sends_the_three_commands_with_paths_from_the_contracts(tmp_path):
    run_dir, sent, steps = job(tmp_path, "clean")
    assert sent == [PLAN_CMD, REVIEW_1, BUILD.format(review="2-review-1")]
    assert not [command for command in sent if "--waive-plan-review" in command]
    assert [(step["name"], step["status"]) for step in steps] == [
        ("1-plan", "succeeded"),
        ("2-review-1", "succeeded"),
        ("3-build", "succeeded"),
    ]
    assert [step["command"] for step in steps] == sent
    assert "Changed by the build step." in (run_dir / "final-tree/README.md").read_text()


def test_a_blocked_review_with_a_revised_copy_gets_one_second_review(tmp_path):
    run_dir, sent, steps = job(tmp_path, "review-fail-once")
    assert sent == [PLAN_CMD, REVIEW_1, REVIEW_2, BUILD.format(review="2-review-2")]
    assert "Revised by the review." in (run_dir / "final-tree" / PLAN).read_text()
    assert [step["status"] for step in steps] == ["succeeded", "blocked", "succeeded", "succeeded"]


def test_a_second_blocked_review_ends_the_job_without_a_build(tmp_path):
    _, sent, steps = job(tmp_path, "review-fail-twice")
    assert sent == [PLAN_CMD, REVIEW_1, REVIEW_2]
    assert (steps[-1]["status"], steps[-1]["reason"]) == ("plan-review", "second review not passed")


@pytest.mark.parametrize(
    ("scenario", "reason"), [("review-no-copy", "no revised copy"), ("review-failed", "review failed")]
)
def test_a_review_that_cannot_be_repaired_ends_the_job_without_a_build(tmp_path, scenario, reason):
    _, sent, steps = job(tmp_path, scenario)
    assert sent == [PLAN_CMD, REVIEW_1]
    assert (steps[-1]["status"], steps[-1]["reason"]) == ("plan-review", reason)


def test_a_contract_that_names_another_command_fails_the_step(tmp_path):
    _, sent, steps = job(tmp_path, "wrong-command")
    assert sent == [PLAN_CMD]
    assert steps[0]["status"] == "step-failed" and "command" in steps[0]["reason"]


def test_a_failed_plan_starts_no_review(tmp_path):
    _, sent, steps = job(tmp_path, "plan-failed")
    assert sent == [PLAN_CMD]
    assert (steps[0]["status"], steps[0]["reason"]) == ("step-failed", "plan status not passed")


def test_a_contract_in_a_sub_folder_of_the_report_folder_is_not_counted(tmp_path):
    _, sent, steps = job(tmp_path, "nested-contract")
    assert len(sent) == 3 and steps[0]["status"] == "succeeded"


@pytest.mark.parametrize(
    ("scenario", "after", "sent", "reason"),
    [
        ("clean", f"sed -i s/PASS/FAIL/ {PLAN.rsplit('/', 1)[0]}/return-contract.yaml", 1, "package verdict FAIL"),
        ("review-fail-once", "rm -rf .dev/job/2-review-1/spec", 2, "no saved copy"),
    ],
)
def test_the_package_verdict_and_the_saved_copy_are_checked(tmp_path, monkeypatch, scenario, after, sent, reason):
    after_each_step(tmp_path, monkeypatch, after)
    _, commands, steps = job(tmp_path, scenario)
    assert len(commands) == sent
    assert (steps[-1]["status"], steps[-1]["reason"]) == ("plan-review", reason)


def test_a_revised_copy_named_only_at_the_top_level_is_no_revised_copy(tmp_path, monkeypatch):
    assert run.revised_copy({"worker_status": "blocked", "revised_copy": "x.md"}) is None
    assert run.revised_copy({"stoprule": {"revised_copy": None}}) is None
    assert run.revised_copy({"stoprule": {"revised_copy": "x.md"}}) == "x.md"
    # the same through a whole job: review 1 is blocked and its contract names the copy only at the top level
    change = f"[ ! -f {CONTRACT_1} ] || sed -i -e '/^stoprule:/d' -e 's/^  revised_copy/revised_copy/' {CONTRACT_1}"
    after_each_step(tmp_path, monkeypatch, change)
    _, sent, steps = job(tmp_path, "review-fail-once")
    assert sent == [PLAN_CMD, REVIEW_1]
    assert (steps[-1]["status"], steps[-1]["reason"]) == ("plan-review", "no revised copy")


def test_a_blocked_review_that_wrote_no_report_is_a_review_stop_and_not_a_failed_step(tmp_path, monkeypatch):
    # the review command writes `report_path: null` when it was refused before any work
    change = f"[ ! -f {CONTRACT_1} ] || sed -i 's#^report_path: .*#report_path: null#' {CONTRACT_1}"
    after_each_step(tmp_path, monkeypatch, change)
    _, sent, steps = job(tmp_path, "review-fail-once")
    assert sent == [PLAN_CMD, REVIEW_1]
    assert (steps[-1]["status"], steps[-1]["reason"]) == ("plan-review", "review blocked before it wrote a report")


def test_a_report_path_may_be_missing_only_when_the_step_was_blocked_or_failed(tmp_path):
    box, contract = contract_folder(tmp_path)
    for status, read in (("blocked", True), ("failed", True), ("succeeded", False), ("partial", False)):
        contract.write_text(json.dumps({"command": PLAN_CMD, "worker_status": status, "report_path": None}))
        fields, failed = run.read_contract(box, ".dev/job/1-plan", PLAN_CMD, 0)
        assert (fields is not None, failed is None) == (read, read)


def test_a_revised_copy_that_is_the_plan_file_itself_still_gets_its_second_review(tmp_path, monkeypatch):
    change = f"[ ! -f {CONTRACT_1} ] || sed -i 's#revised_copy: \".*\"#revised_copy: \"{PLAN}\"#' {CONTRACT_1}"
    after_each_step(tmp_path, monkeypatch, change)
    _, sent, steps = job(tmp_path, "review-fail-once")
    assert sent == [PLAN_CMD, REVIEW_1, REVIEW_2, BUILD.format(review="2-review-2")]
    assert [step["status"] for step in steps] == ["succeeded", "blocked", "succeeded", "succeeded"]


def test_a_hand_over_that_fails_is_recorded_on_the_step_and_ends_the_job(tmp_path, monkeypatch):
    # after review 1 the plan file is a folder, so the revised copy cannot be put in its place
    after_each_step(tmp_path, monkeypatch, f"[ ! -d .dev/job/2-review-1 ] || {{ rm -rf {PLAN} && mkdir {PLAN}; }}")
    _, sent, steps = job(tmp_path, "review-fail-once")
    assert sent == [PLAN_CMD, REVIEW_1]
    assert (steps[-1]["name"], steps[-1]["status"]) == ("2-review-1", "step-failed")
    assert "hand-over" in steps[-1]["reason"] and "IsADirectoryError" in steps[-1]["reason"]


def test_an_error_nobody_listed_is_recorded_on_the_step_and_ends_the_job(tmp_path, monkeypatch):
    real = run.read_contract

    def read_contract(box, report_dir, command, started):
        if report_dir == ".dev/job/2-review-1":
            raise RuntimeError("an error no check foresaw")
        return real(box, report_dir, command, started)

    monkeypatch.setattr(run, "read_contract", read_contract)
    _, sent, steps = job(tmp_path, "clean")
    assert sent == [PLAN_CMD, REVIEW_1]
    assert [(step["name"], step["status"]) for step in steps] == [("1-plan", "succeeded"), ("2-review-1", "step-failed")]
    assert "contract check" in steps[-1]["reason"] and "RuntimeError" in steps[-1]["reason"]


def test_a_failed_collection_still_leaves_the_run_record_and_no_job_folder(tmp_path, monkeypatch):
    def collect(box, run_dir):
        raise OSError("the disk is full")

    monkeypatch.setattr(run.sandbox, "collect", collect)
    world, build_options = options(tmp_path)
    with pytest.raises(OSError, match="the disk is full"):
        run.run_job("J1", None, "B", 1, False, workflow_commit="HEAD", runs_dir=tmp_path / "runs", build_options=build_options)
    (record,) = (tmp_path / "runs").glob("*/run.json")
    assert len(json.loads(record.read_text())["steps"]) == 3
    assert not list(world.base.glob("job-*"))


def contract_folder(tmp_path):
    box = build(make_world(tmp_path))
    folder = box.repo / ".dev/job/1-plan"
    folder.mkdir(parents=True)
    return box, folder / "return-contract.yaml"


@pytest.mark.parametrize(
    "name", ["x" * 5000, "a\0b", "r.md --waive-plan-review", "--waive-plan-review", "a\tb", "a\u00a0b", "bad\udc80.md"]
)
def test_a_report_path_that_names_no_usable_file_fails_the_check(tmp_path, name):
    box, contract = contract_folder(tmp_path)
    if len(name) < 100 and "\0" not in name:
        (box.repo / name).write_text("an existing file whose name would add an option to the next command\n")
    contract.write_text(json.dumps({"command": PLAN_CMD, "worker_status": "succeeded", "report_path": name}))
    failed = (None, "report path names no file in the job repository or cannot go into a command")
    assert run.read_contract(box, ".dev/job/1-plan", PLAN_CMD, 0) == failed


@pytest.mark.parametrize("text", ["[" * 3000 + "]" * 3000, "a: !!bool maybe", "a: !!timestamp x", "!!map [a]"])
def test_a_contract_that_cannot_be_read_fails_the_check(tmp_path, text):
    box, contract = contract_folder(tmp_path)
    contract.write_text(text)
    fields, failed = run.read_contract(box, ".dev/job/1-plan", PLAN_CMD, 0)
    assert fields is None and "not readable" in failed


def test_the_session_gets_only_the_environment_of_the_box(tmp_path, monkeypatch):
    box = build(make_world(tmp_path))
    monkeypatch.setenv("GH_TOKEN", GH)

    def session(live):
        return run.JobSession(box, "1-plan", PLAN_CMD, (60, 5, 150), live=live, scenario="clean")

    command = session(True).build_command()
    assert command[0] == "claude"
    assert "--no-session-persistence" not in command and "--dangerously-skip-permissions" not in command
    text = " ".join(command)
    assert "--setting-sources user" in text and "--strict-mcp-config" in text and f"--tools {TOOLS}" in text
    assert "--max-budget-usd 5" in text and "--max-turns 150" in text and "--output-format stream-json" in text
    assert session(True).build_env() == box.env
    assert session(False).build_command()[0] == str(run.STANDIN)
    added = {"STANDIN_SCENARIO": "clean", "STANDIN_LOG": str(box.root / "standin-claude.log")}
    assert session(False).build_env() == {**box.env, **added}
