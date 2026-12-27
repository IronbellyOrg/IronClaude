"""The limits of a job, the lock of its cell, the run record and the command line."""

import fcntl
import json
import os
import shutil
import signal
import subprocess
import threading
import time

import pytest
import run
from test_sandbox import TOKEN
from test_steps import PLAN, options

pytestmark = pytest.mark.usefixtures("no_workflow_copy")

FIELDS = {
    "run_id", "job", "fault", "arm", "repeat", "attempt", "workflow_commit", "manifest_sha256", "versions", "live",
    "uv_cache", "steps", "usd", "permission_refusals", "protected", "hidden_check", "seeded_defect",
    "stale_lock_replaced", "parallel", "seeded",
}  # fmt: skip
STEP_FIELDS = {
    "name", "command", "exit", "seconds", "limit_reached", "status", "reason", "usd", "turns", "permission_refusals",
    "contract_path", "stream_path",
}  # fmt: skip
STEPS = ["1-plan", "2-review-1", "3-build"]


def job(tmp_path, scenario="clean", **more):
    """Run J1 with the fake `claude`; returns the run folder and its run record."""
    run_dir = run.run_job(
        "J1", None, "B", 1, False, workflow_commit="HEAD", scenario=scenario, runs_dir=tmp_path / "runs",
        build_options=options(tmp_path)[1], **more,
    )  # fmt: skip
    return run_dir, json.loads((run_dir / "run.json").read_text())


def command_line(tmp_path, monkeypatch, *args):
    """Run the command line on a made-up machine; returns the exit code and what `build` was given."""
    world, build_options = options(tmp_path)
    given, real = {}, run.sandbox.build

    def build(job_dir, commit, fault, proxy_url, **kwargs):
        given.update(kwargs, commit=commit)
        return real(job_dir, commit, fault, proxy_url, **{**kwargs, **build_options})

    monkeypatch.setattr(run.sandbox, "build", build)
    monkeypatch.setattr(run, "RUNS", tmp_path / "runs")
    return run.main(["job", "--job", "J1", *args]), given


def record_of(tmp_path):
    (path,) = (tmp_path / "runs").glob("*/run.json")
    return json.loads(path.read_text())


def session_groups(monkeypatch):
    """The process group of every session the runner starts, as the lock is told about it."""
    seen, real = [], run.Lock.session

    def session(self, group):
        seen.append(group)
        real(self, group)

    monkeypatch.setattr(run.Lock, "session", session)
    return seen


def gone(group):
    try:
        os.killpg(group, 0)
    except ProcessLookupError:
        return True
    return False


def fake_with_a_child(tmp_path, monkeypatch):
    """Make the fake `claude` leave a second process in its group."""
    wrapper = tmp_path / "claude-with-a-child"
    wrapper.write_text(f'#!/bin/sh\nsleep 60 &\nexec "{run.STANDIN}" "$@"\n')
    wrapper.chmod(0o755)
    monkeypatch.setattr(run, "STANDIN", wrapper)


def fake_without_result(tmp_path, monkeypatch):
    """Make the fake `claude` leave the `result` record, and so the cost, out of its stream."""
    wrapper = tmp_path / "claude-without-result"
    wrapper.write_text(f'#!/bin/sh\n"{run.STANDIN}" "$@" | grep -v \'"type": "result"\'\n')
    wrapper.chmod(0o755)
    monkeypatch.setattr(run, "STANDIN", wrapper)


def dead_pid():
    child = subprocess.Popen(["true"])
    child.wait()
    return child.pid


def lock_file(tmp_path, runner, group):
    path = tmp_path / "runs/locks/J1-B-1.lock"
    path.parent.mkdir(parents=True)
    path.write_text(json.dumps({"runner": runner, "group": group}))
    return path


def test_a_session_over_its_time_limit_is_ended_with_its_whole_group(tmp_path, monkeypatch):
    monkeypatch.setattr(run, "LIMITS", {**run.LIMITS, "plan": (1, 5, 150)})
    fake_with_a_child(tmp_path, monkeypatch)
    groups = session_groups(monkeypatch)
    _, record = job(tmp_path, "slow")
    (step,) = record["steps"]
    assert step["limit_reached"] == "time" and step["status"] == "step-failed" and step["exit"] == 124
    assert len(groups) == 1 and gone(groups[0])


def test_a_job_limit_smaller_than_the_steps_shortens_the_last_step(tmp_path, monkeypatch):
    seconds = []

    class Session(run.JobSession):
        def __init__(self, box, name, command, limits, **more):
            seconds.append(limits[0])
            super().__init__(box, name, command, limits, **more)

    monkeypatch.setattr(run, "JobSession", Session)
    monkeypatch.setattr(run, "LIMITS", {"plan": (5, 5, 150), "review": (5, 5, 100), "build": (30, 15, 200)})
    monkeypatch.setattr(run, "JOB_LIMITS", (20, 30))
    _, record = job(tmp_path)
    assert seconds[:2] == [5, 5] and 5 < seconds[2] < 20
    assert [step["limit_reached"] for step in record["steps"]] == [None, None, None]


def test_a_job_limit_that_is_used_up_starts_no_further_step(tmp_path, monkeypatch):
    monkeypatch.setattr(run, "JOB_LIMITS", (0, 30))
    _, record = job(tmp_path)
    (step,) = record["steps"]
    assert (step["limit_reached"], step["status"], step["exit"]) == ("time", "step-failed", None)
    assert not (tmp_path / "runs" / record["run_id"] / "standin-claude.log").exists()


def test_a_step_that_reports_no_cost_counts_at_its_own_limit_against_the_job_limit(tmp_path, monkeypatch):
    usd = []

    class Session(run.JobSession):
        def __init__(self, box, name, command, limits, **more):
            usd.append(limits[1])
            super().__init__(box, name, command, limits, **more)

    monkeypatch.setattr(run, "JobSession", Session)
    monkeypatch.setattr(run, "JOB_LIMITS", (115 * 60, 8))
    fake_without_result(tmp_path, monkeypatch)
    _, record = job(tmp_path)
    assert usd == [5, 3]  # the plan counted as 5 USD, the review as its 3: nothing is left for the build
    last = record["steps"][-1]
    assert (last["name"], last["limit_reached"], last["exit"]) == ("3-build", "usd", None)
    assert record["usd"] is None and "ran without one counted at its own limit" in record["usd_note"]


def test_a_runner_that_is_told_to_stop_still_ends_the_session_and_removes_the_job_folder_and_the_lock(
    tmp_path, monkeypatch
):
    slow = tmp_path / "claude-slow"
    slow.write_text("#!/bin/sh\nsleep 30\n")
    slow.chmod(0o755)
    monkeypatch.setattr(run, "STANDIN", slow)
    groups, real = [], run.Lock.session

    def session(self, group):
        groups.append(group)
        real(self, group)
        # without a handler the signal would end this test run too
        assert signal.getsignal(signal.SIGTERM) is not signal.SIG_DFL, "a stop signal would skip the clean-up"
        os.kill(os.getpid(), signal.SIGTERM)

    monkeypatch.setattr(run.Lock, "session", session)
    before = {number: signal.getsignal(number) for number in (signal.SIGTERM, signal.SIGHUP)}
    try:
        with pytest.raises(SystemExit) as stopped:
            command_line(tmp_path, monkeypatch, "--workflow-commit", "HEAD")
    finally:
        for number, handler in before.items():
            signal.signal(number, handler)
    assert stopped.value.code == 128 + signal.SIGTERM
    assert len(groups) == 1 and gone(groups[0])
    assert not list((tmp_path / "base").glob("job-*")) and not list((tmp_path / "runs/locks").iterdir())


def test_a_live_runner_that_is_told_to_stop_also_stops_its_proxy(tmp_path, monkeypatch):
    world, build_options = options(tmp_path)
    world.environ.update(ANTHROPIC_AUTH_TOKEN=TOKEN, GW_PROXY_UPSTREAM="https://gateway.invalid")
    stopped = []

    def steps(box, lock, **more):
        os.kill(os.getpid(), signal.SIGTERM)
        time.sleep(5)
        raise AssertionError("the stop signal did not end the steps")

    monkeypatch.setattr(run.proxy, "start", lambda slot, **more: ("http://127.0.0.1:31101", None))
    monkeypatch.setattr(run.proxy, "stop", stopped.append)
    monkeypatch.setattr(run, "run_steps", steps)
    before = signal.signal(signal.SIGTERM, run._stop)
    try:
        with pytest.raises(SystemExit):
            run.run_job(
                "J1", None, "B", 1, True, cap_usd=150, workflow_commit="HEAD", runs_dir=tmp_path / "runs", build_options=build_options
            )
    finally:
        signal.signal(signal.SIGTERM, before)
    assert stopped == [run.PROXY_SLOT]
    assert not list(world.base.glob("job-*")) and not list((tmp_path / "runs/locks").iterdir())


def test_a_credential_in_a_path_a_session_chose_is_not_written_into_the_run_record(tmp_path, monkeypatch):
    world, build_options = options(tmp_path)
    world.environ.update(ANTHROPIC_AUTH_TOKEN=TOKEN, GW_PROXY_UPSTREAM="https://gateway.invalid")
    step = {"name": "3-build", "command": f"/sc:implement plans/{TOKEN}.md", "usd": 1.0, "permission_refusals": 0}
    protected = {"start": {f"repo/suite/{TOKEN}": "0" * 64}}  # a file name is a key there
    facts = {"protected": protected, "seeded_defect": {"plan_file": f"plans/{TOKEN}.md", "added": []}}
    monkeypatch.setattr(run.proxy, "start", lambda slot, **more: ("http://127.0.0.1:31101", None))
    monkeypatch.setattr(run.proxy, "stop", lambda slot: None)
    monkeypatch.setattr(run, "run_steps", lambda box, lock, **more: ([step], facts))
    run_dir = run.run_job(
        "J1", None, "B", 1, True, cap_usd=150, workflow_commit="HEAD", runs_dir=tmp_path / "runs", build_options=build_options
    )
    text = (run_dir / "run.json").read_text()
    assert TOKEN not in text and "/sc:implement plans/" in text and json.loads(text)["usd"] == 1.0


def test_two_launches_that_find_the_same_stale_lock_do_not_both_get_the_cell(tmp_path, monkeypatch):
    path = lock_file(tmp_path, dead_pid(), None)
    second, real = [], run._alive

    def alive(*args, **more):
        if not second:  # the second launch comes while the first is judging the stale lock
            second.append("started")
            try:
                second.append(run.Lock(path))
            except run.Refused:
                second.append("refused")
        return real(*args, **more)

    monkeypatch.setattr(run, "_alive", alive)
    first = run.Lock(path)
    assert second == ["started", "refused"] and first.replaced is True
    assert json.loads(path.read_text()) == {"runner": os.getpid(), "group": None}


def test_a_second_launch_of_a_held_cell_exits_2_and_starts_no_session(tmp_path, monkeypatch, capsys):
    lock = lock_file(tmp_path, os.getpid(), None)
    code, given = command_line(tmp_path, monkeypatch, "--workflow-commit", "HEAD")
    assert code == 2 and given == {} and "locked" in capsys.readouterr().err
    assert json.loads(lock.read_text()) == {"runner": os.getpid(), "group": None}
    assert [path.name for path in (tmp_path / "runs").iterdir()] == ["locks"]


def test_a_lock_whose_runner_and_group_are_gone_is_replaced(tmp_path):
    pid = dead_pid()
    lock = lock_file(tmp_path, pid, pid)
    _, record = job(tmp_path)
    assert record["stale_lock_replaced"] is True and len(record["steps"]) == 3 and not lock.exists()


def test_a_lock_whose_session_group_lives_refuses_the_launch_and_kills_nothing(tmp_path):
    sleeper = subprocess.Popen(["sleep", "30"], start_new_session=True)
    try:
        lock = lock_file(tmp_path, dead_pid(), sleeper.pid)
        with pytest.raises(run.Refused):
            job(tmp_path)
        assert sleeper.poll() is None and json.loads(lock.read_text())["group"] == sleeper.pid
        assert [path.name for path in (tmp_path / "runs").iterdir()] == ["locks"]
        assert not list((tmp_path / "base").glob("job-*"))
    finally:
        sleeper.kill()
        sleeper.wait()


def test_a_lock_that_cannot_be_read_refuses_the_launch(tmp_path):
    lock_file(tmp_path, 0, None).write_text("")
    with pytest.raises(run.Refused):
        job(tmp_path)


def test_an_error_inside_a_step_leaves_no_group_and_no_lock(tmp_path, monkeypatch):
    def wait(self):
        raise RuntimeError("the session could not be waited for")

    monkeypatch.setattr(run.JobSession, "wait", wait)
    fake_with_a_child(tmp_path, monkeypatch)
    groups = session_groups(monkeypatch)
    _, record = job(tmp_path, "slow")
    assert record["steps"][0]["reason"] == "session failed: RuntimeError"
    assert len(groups) == 1 and gone(groups[0])
    assert not list((tmp_path / "runs/locks").iterdir())


def test_the_record_of_a_clean_run_holds_every_field(tmp_path):
    run_dir, record = job(tmp_path)
    assert FIELDS <= set(record)
    assert [step["name"] for step in record["steps"]] == STEPS
    for step in record["steps"]:
        assert STEP_FIELDS <= set(step)
        assert (step["status"], step["reason"], step["limit_reached"]) == ("succeeded", None, None)
        assert (step["usd"], step["turns"], step["permission_refusals"]) == (0.0, 1, 0)
        assert (run_dir / step["stream_path"]).is_file()
    assert (record["usd"], record["permission_refusals"]) == (0.0, 0)
    assert (record["attempt"], record["parallel"], record["live"], record["uv_cache"]) == (1, 1, False, "empty")
    assert record["versions"]["claude"] == "not read" and record["versions"]["python"]
    assert (record["manifest_sha256"], record["seeded_defect"], record["stale_lock_replaced"]) == (None, None, False)
    check = record["hidden_check"]  # J1 has a check, and the unchanged repository fails it
    assert record["hidden_check_reason"] is None and check["exit"] == 0
    assert False in json.loads(check["output"]).values()
    assert set(record["protected"]) == {"start", *STEPS} and record["protected"]["start"]
    assert all(hashes == record["protected"]["start"] for hashes in record["protected"].values())
    for name in ("reports", "sessions", "streams", "final-tree"):
        assert (run_dir / name).is_dir()
    assert sorted(path.name for path in (run_dir / "streams").glob("*.jsonl")) == [f"{name}.jsonl" for name in STEPS]
    assert json.loads((run_dir / "started.json").read_text())["run_id"] == record["run_id"] == run_dir.name
    assert not list((tmp_path / "base").glob("job-*")) and not list((tmp_path / "runs/locks").iterdir())


def test_refused_permissions_are_counted_for_the_step_and_the_job(tmp_path):
    _, record = job(tmp_path, "refused")
    assert record["steps"][0]["permission_refusals"] == 2 and record["permission_refusals"] >= 2


def test_a_stream_without_a_result_record_gives_null_and_never_zero(tmp_path, monkeypatch):
    fake_without_result(tmp_path, monkeypatch)
    _, record = job(tmp_path)
    assert len(record["steps"]) == 3
    for step in record["steps"]:
        assert (step["usd"], step["turns"], step["permission_refusals"]) == (None, None, None)
    assert (record["usd"], record["permission_refusals"]) == (None, None)


def test_a_cost_that_only_some_steps_report_is_marked_partial(tmp_path):
    stream = tmp_path / "s.jsonl"
    stream.write_text('not json\n[1]\n{"type": "result", "total_cost_usd": "1"}\n{"type": "result", "num_turns": 3}\n')
    assert run.read_result(stream) == {"usd": None, "turns": 3, "permission_refusals": None}
    steps = [{"usd": 1.5}, {"usd": None}, {"usd": 0.5}]
    note = "partial, 2 of 3 steps reported a cost; a step that ran without one counted at its own limit for the job limit"
    assert run.cost(steps) == {"usd": 2.0, "usd_note": note}


def test_a_contract_that_names_another_command_is_recorded_as_a_failed_step(tmp_path):
    _, record = job(tmp_path, "wrong-command")
    (step,) = record["steps"]
    assert step["status"] == "step-failed" and "command" in step["reason"]


def test_without_live_only_the_fake_claude_runs_and_no_proxy_starts(tmp_path, monkeypatch):
    loud = tmp_path / "loud"
    loud.mkdir()
    (loud / "claude").write_text(f'#!/bin/sh\necho run >> "{loud}/was-run"\nexit 1\n')
    (loud / "claude").chmod(0o755)
    monkeypatch.setenv("PATH", f"{loud}{os.pathsep}{os.environ['PATH']}")
    started = []
    monkeypatch.setattr(run.proxy, "start", lambda *args, **more: started.append(args))
    code, given = command_line(tmp_path, monkeypatch, "--workflow-commit", "HEAD")
    record = record_of(tmp_path)
    assert code == 0 and given["live"] is False and record["live"] is False
    assert [step["status"] for step in record["steps"]] == ["succeeded"] * 3
    assert started == [] and not (loud / "was-run").exists()


def test_the_default_workflow_commit_is_what_git_says_about_origin_integration(tmp_path, monkeypatch):
    real = subprocess.run

    def fake_run(argv, *args, **more):
        if list(argv) == ["git", "rev-parse", "--verify", "origin/integration^{commit}"]:
            return subprocess.CompletedProcess(argv, 0, stdout="abc123\n", stderr="")
        return real(argv, *args, **more)

    monkeypatch.setattr(run.subprocess, "run", fake_run)
    code, given = command_line(tmp_path, monkeypatch)
    assert code == 0 and given["commit"] == "abc123" and record_of(tmp_path)["workflow_commit"] == "abc123"


def test_a_workflow_commit_given_by_name_is_recorded_as_the_commit_it_names(tmp_path, monkeypatch):
    named = subprocess.run(["git", "rev-parse", "HEAD"], cwd=run.SUITE, capture_output=True, text=True).stdout.strip()
    code, given = command_line(tmp_path, monkeypatch, "--workflow-commit", "HEAD")
    assert code == 0 and len(named) == 40
    assert given["commit"] == named and record_of(tmp_path)["workflow_commit"] == named


@pytest.mark.parametrize("name", ["no-such-name", "--x", "HEAD:README.md"])
def test_a_workflow_commit_that_names_no_commit_is_refused_before_any_work(tmp_path, monkeypatch, name):
    code, given = command_line(tmp_path, monkeypatch, f"--workflow-commit={name}")
    assert code == 2 and given == {} and not (tmp_path / "runs").exists()


def test_seed_defect_adds_two_criteria_that_cannot_both_hold(tmp_path):
    run_dir, record = job(tmp_path, seed=True)
    handed = (run_dir / "reports/2-review-1/spec" / PLAN.rsplit("/", 1)[1]).read_text()
    first_task = handed.split("## Task 2")[0]
    assert all(bullet + "\n" in first_task for bullet in run.SEEDED) and "- The option exists.\n" in first_task
    assert handed.count("Acceptance criteria:\n- ") == 2  # every task keeps its criteria
    assert record["seeded_defect"] == {"plan_file": PLAN, "added": list(run.SEEDED)}
    assert len(record["steps"]) == 3


def test_the_hidden_check_of_a_job_runs_on_a_copy_of_the_working_folder(tmp_path, monkeypatch):
    jobs = tmp_path / "jobs"
    shutil.copytree(run.JOBS / "J1", jobs / "J1")
    check = "import pathlib, sys\npathlib.Path(sys.argv[1], 'touched').write_text('x')\nprint('checked')\nsys.exit(3)\n"
    (jobs / "J1/hidden_check.py").write_text(check)
    monkeypatch.setattr(run, "JOBS", jobs)
    run_dir, record = job(tmp_path)
    assert record["hidden_check"] == {"exit": 3, "output": "checked\n"} and record["hidden_check_reason"] is None
    assert not (run_dir / "final-tree/touched").exists()


def test_a_live_run_goes_through_one_proxy_that_stops_after_the_sessions(tmp_path, monkeypatch):
    world, build_options = options(tmp_path)
    world.environ.update(ANTHROPIC_AUTH_TOKEN=TOKEN, GW_PROXY_UPSTREAM="https://gateway.invalid")
    calls, log = [], tmp_path / "raw-proxy.log"

    def start(slot, **more):
        calls.append(("start", slot, more))
        log.write_text(f"a line with {TOKEN}\n")
        return "http://127.0.0.1:31101", log

    def steps(box, lock, **more):
        calls.append(("steps", box.env["ANTHROPIC_BASE_URL"], more["live"]))
        return [], {"protected": {}, "seeded_defect": None}

    monkeypatch.setattr(run.proxy, "start", start)
    monkeypatch.setattr(run.proxy, "stop", lambda slot: calls.append(("stop", slot)))
    monkeypatch.setattr(run, "run_steps", steps)
    run_dir = run.run_job(
        "J1", None, "B", 1, True, cap_usd=150, workflow_commit="HEAD", runs_dir=tmp_path / "runs", build_options=build_options
    )
    assert calls == [
        ("start", 1, {"upstream": "https://gateway.invalid"}),
        ("steps", "http://127.0.0.1:31101", True),
        ("stop", 1),
    ]
    kept = (run_dir / "proxy.log").read_text()
    assert "a line with" in kept and TOKEN not in kept
    assert json.loads((run_dir / "run.json").read_text())["live"] is True


def test_a_live_run_without_a_gateway_address_exits_2(tmp_path, monkeypatch):
    world, build_options = options(tmp_path)
    with pytest.raises(run.Refused, match="gateway address"):
        run.run_job("J1", None, "B", 1, True, cap_usd=150, workflow_commit="HEAD", runs_dir=tmp_path / "runs", build_options=build_options)
    assert not list((tmp_path / "runs/locks").iterdir())


def test_a_refused_build_exits_2_and_an_error_after_the_sessions_does_not(tmp_path, monkeypatch, capsys):
    def refuse(*args, **more):
        raise run.sandbox.SandboxError("E-NO-SPACE", "under 5 GB free")

    real = run.sandbox.build
    monkeypatch.setattr(run.sandbox, "build", refuse)
    monkeypatch.setattr(run, "RUNS", tmp_path / "runs")
    assert run.main(["job", "--job", "J1", "--workflow-commit", "HEAD"]) == 2
    assert "E-NO-SPACE" in capsys.readouterr().err and not list((tmp_path / "runs/locks").iterdir())

    # exit code 2 always means that no session started: an error of the clean-up is not turned into it
    monkeypatch.setattr(run.sandbox, "build", real)
    monkeypatch.setattr(run.sandbox, "remove", refuse)
    with pytest.raises(run.sandbox.SandboxError):
        command_line(tmp_path, monkeypatch, "--workflow-commit", "HEAD")
    assert len(record_of(tmp_path)["steps"]) == 3


@pytest.mark.parametrize("args", [["--job", "../J1"], ["--job", "J9"], ["--job", "J1", "--arm", "a/b"]])
def test_a_name_that_is_no_job_or_no_plain_word_is_refused(tmp_path, monkeypatch, args):
    monkeypatch.setattr(run, "RUNS", tmp_path / "runs")
    with pytest.raises(SystemExit) as refused:
        run.main(["job", *args, "--workflow-commit", "HEAD"])
    assert refused.value.code == 2 and not (tmp_path / "runs").exists()


def _made_run(runs, name, steps=None, **launch):
    folder = runs / name
    folder.mkdir(parents=True)
    fields = {"manifest_sha256": None, "live": True, **launch}
    (folder / "started.json").write_text(json.dumps({"run_id": name, **fields}))
    if steps is not None:
        (folder / "run.json").write_text(json.dumps({"steps": [{"name": n, "usd": usd} for n, usd in steps]}))


def test_the_money_counted_is_that_of_this_freeze_s_live_runs(tmp_path):
    _made_run(tmp_path, "a", [("1-plan", 1.5), ("2-review-1", None), ("3-build", 2.0)])  # 1.5 + 5 + 2
    _made_run(tmp_path, "crashed")  # no run.json: the job's limit
    _made_run(tmp_path, "stand-in", [("1-plan", 9.0)], live=False)
    _made_run(tmp_path, "other-freeze", [("1-plan", 9.0)], manifest_sha256="x")
    (tmp_path / "part-1").mkdir()
    (tmp_path / "part-1/started.json").write_text('{"run_id": "part-1"}')  # no launch fields
    assert run.counted(tmp_path) == 8.5 + 30


@pytest.mark.parametrize("cap, fits", [(68.5, True), (68.4, False), (None, False), (float("nan"), False)])
def test_a_live_job_starts_only_when_its_limit_fits_under_the_cap(tmp_path, monkeypatch, cap, fits):
    world, build_options = options(tmp_path)
    world.environ.update(ANTHROPIC_AUTH_TOKEN=TOKEN, GW_PROXY_UPSTREAM="https://gateway.invalid")
    _made_run(tmp_path / "runs", "a", [("1-plan", 8.5)])
    _made_run(tmp_path / "runs", "crashed")
    monkeypatch.setattr(run.proxy, "start", lambda slot, **more: ("http://127.0.0.1:31101", None))
    monkeypatch.setattr(run.proxy, "stop", lambda slot: None)
    ran = []
    monkeypatch.setattr(run, "run_steps", lambda box, lock, **more: ran.append(1) or ([], {}))

    def start():
        return run.run_job(
            "J1", None, "B", 1, True, cap_usd=cap, workflow_commit="HEAD", runs_dir=tmp_path / "runs",
            build_options=build_options,
        )  # fmt: skip

    if fits:
        assert start().is_dir() and ran
    else:
        with pytest.raises(run.Refused):
            start()
        assert not ran and not list((tmp_path / "runs").glob("J1-*"))


def test_a_job_that_waits_for_the_check_sees_the_one_that_passed_it(tmp_path):
    runs, seen = tmp_path, []
    held = os.open(runs, os.O_RDONLY)
    fcntl.flock(held, fcntl.LOCK_EX)
    waiting = threading.Thread(target=lambda: seen.append(_reserve(runs)))
    waiting.start()
    waiting.join(timeout=0.5)
    assert not seen and waiting.is_alive()  # it waits for the check that is being made
    _made_run(runs, "first")  # the job that holds the check writes its folder, then lets go
    os.close(held)
    waiting.join(timeout=10)
    assert seen == ["refused"]


def _reserve(runs):
    try:
        run.reserve(runs / "second", {"live": True, "manifest_sha256": None}, 45)
    except run.CapReached:
        return "refused"
    return "passed"
