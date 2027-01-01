"""Issue 1770: coded command errors and the decide supervisor (no model call)."""

from __future__ import annotations

import json
import subprocess
import sys
import textwrap
from pathlib import Path

import pytest

FIX = Path(__file__).resolve().parent / "fixtures"
sys.path.insert(0, str(FIX))

import runner_fakes as fk  # noqa: E402

from superclaude.cli.review.decide.eval import (  # noqa: E402
    _proc,
    case_audit,
    cases,
    evidence,
    freeze,
    harvest,
    leak,
    probes,
    proxy,
    runner,
)
from superclaude.cli.review.decide.eval.runner_decide import (  # noqa: E402
    DecideSupervisor,
)
from superclaude.cli.review.decide.eval.runner_env import (  # noqa: E402
    InputGuard,
    RunnerError,
    SupervisorLocked,
    launcher_files,
)

TIMEOUT = subprocess.TimeoutExpired(["git"], 60)


def raising(exc: BaseException):
    def fail(*_args, **_kwargs):
        raise exc

    return fail


def one_line(capsys, fn, args, code: str, exit_code: int = 1) -> None:
    with pytest.raises(SystemExit) as stop:
        fn(args)
    err = capsys.readouterr().err.strip()
    assert stop.value.code == exit_code and err.startswith(f"{code}: ")
    assert "Traceback" not in err


@pytest.mark.parametrize(
    "exc,code",
    [
        (proxy.ProxyError("no proxy"), "E-PROXY"),
        (evidence.EvidenceError("bad log"), "E-EVIDENCE"),
        (TIMEOUT, "E-TIMEOUT"),
        (FileNotFoundError("gone"), "E-FILE"),
        (UnicodeDecodeError("utf-8", b"\xff", 0, 1, "bad byte"), "E-NOT-UTF8"),
    ],
)
def test_the_runner_commands_name_every_error(capsys, exc, code):
    one_line(capsys, runner.guarded(raising(exc)), [], code)


def test_case_audit_names_a_timeout(tmp_path, capsys, monkeypatch):
    monkeypatch.setattr(case_audit, "_run", raising(TIMEOUT))
    one_line(
        capsys, case_audit.case_audit_main, ["--study", str(tmp_path)], "E-TIMEOUT"
    )


@pytest.mark.parametrize("command", ["freeze", "verify"])
def test_freeze_and_verify_name_a_timeout(tmp_path, capsys, monkeypatch, command):
    monkeypatch.setattr(freeze, "_private_of", lambda ns: tmp_path)
    monkeypatch.setattr(freeze, f"{command}_study", raising(TIMEOUT))
    one_line(
        capsys,
        getattr(freeze, f"{command}_main"),
        ["--study", str(tmp_path)],
        "E-TIMEOUT",
    )


def test_the_leak_commands_name_a_timeout_and_an_unreadable_file(
    tmp_path, capsys, monkeypatch
):
    monkeypatch.setattr(leak, "guard_staged", raising(_proc.Timeout(["git"], 60)))
    one_line(capsys, leak.leak_guard_main, ["--study", str(tmp_path)], "E-TIMEOUT")
    monkeypatch.setattr(leak, "audit_study", raising(PermissionError("locked")))
    one_line(capsys, leak.audit_main, ["--study", str(tmp_path)], "E-FILE")
    (tmp_path / "cases").mkdir()
    (tmp_path / "cases" / "c01.public.json").write_text("{}")
    monkeypatch.setattr(leak, "check_case", raising(PermissionError("locked")))
    one_line(capsys, leak.leak_check_main, ["--study", str(tmp_path)], "E-FILE")


def test_build_probes_and_select_name_a_file_that_is_not_utf_8(tmp_path, capsys):
    bad = tmp_path / "bad.json"
    bad.write_bytes(b"\xff\xfe")
    one_line(capsys, probes.build_probes_main, ["--spec", str(bad)], "E-SPEC", 2)
    one_line(capsys, harvest.select_main, ["--pool", str(bad)], "E-ERROR")
    args = ["--spec", str(bad), "--study", "s1", "--data-root", str(tmp_path / "d")]
    one_line(capsys, cases.build_case_main, args, "E-SPEC", 2)


def test_every_launcher_is_recorded_by_freeze():
    names = {name for name, _ in freeze.LAUNCHERS}
    assert {p.name for p in launcher_files()} <= names


# ---------------------------------------------------------------- the supervisor


def supervisor(tmp_path: Path) -> DecideSupervisor:
    return DecideSupervisor(
        tmp_path / "private",
        study_id="s1",
        freeze_root=fk.ROOT,
        deps=fk.Fakes().deps(tmp_path, environ={"HOME": str(tmp_path), "PATH": ""}),
        upstream=fk.UPSTREAM,
        proxy_script=tmp_path / "proxy.py",
        slots=2,
        bare=False,
        guard=InputGuard(),
    )


def test_a_start_that_fails_releases_the_lock(tmp_path):
    state = tmp_path / "private" / "run-state.json"
    state.parent.mkdir()
    state.write_text("{not json")
    with pytest.raises(RunnerError):
        supervisor(tmp_path).acquire()
    state.unlink()
    with supervisor(tmp_path):
        pass


def test_a_refused_second_supervisor_leaves_the_scratch_folder(tmp_path):
    with supervisor(tmp_path) as first:
        kept = first.private / "scratch" / "kept"
        kept.mkdir(parents=True)
        with pytest.raises(SupervisorLocked):
            supervisor(tmp_path).acquire()
        assert kept.is_dir()


CHILD = """
import concurrent.futures, pathlib, subprocess, sys, time
sys.path[:0] = [{fix!r}, {here!r}]
from test_runner_decide import supervisor
from superclaude.cli.review.decide.eval import runner_decide

root = pathlib.Path({root!r})
presses = {presses}

def slow(self, unit):
    child = subprocess.Popen(["sleep", "{seconds}"], start_new_session=True)
    (root / "pid").write_text(str(child.pid))
    child.wait()
    (root / "finished").write_text("yes")

def wait(pending, **kw):
    global presses
    while not (root / "pid").exists():
        time.sleep(0.01)
    if presses:
        presses -= 1
        raise KeyboardInterrupt
    return concurrent.futures.wait(pending, **kw)

runner_decide.DecideSupervisor.run_unit = slow
runner_decide.wait = wait
with supervisor(root) as sup:
    try:
        sup.run_parallel([None])
    except KeyboardInterrupt:
        sys.exit(7)
"""


def child(tmp_path: Path, presses: int, seconds: int) -> subprocess.CompletedProcess:
    script = CHILD.format(
        fix=str(FIX),
        here=str(FIX.parent),
        root=str(tmp_path),
        presses=presses,
        seconds=seconds,
    )
    return subprocess.run(
        [sys.executable, "-c", textwrap.dedent(script)],
        capture_output=True,
        text=True,
        timeout=60,
    )


def test_one_ctrl_c_lets_the_running_call_finish(tmp_path):
    done = child(tmp_path, presses=1, seconds=1)
    assert done.returncode == 7, done.stderr
    assert (tmp_path / "finished").exists() and "press Ctrl-C again" in done.stderr


def test_a_second_ctrl_c_kills_the_running_call_and_frees_the_study(tmp_path):
    done = child(tmp_path, presses=2, seconds=60)
    assert done.returncode == 130, done.stderr
    assert not (tmp_path / "finished").exists()
    pid = (tmp_path / "pid").read_text()
    stat = Path(f"/proc/{pid}/stat")
    assert not stat.exists() or stat.read_text().rsplit(")", 1)[1].split()[0] == "Z"
    with supervisor(tmp_path):
        pass


def test_the_state_of_a_stopped_run_stays_readable(tmp_path):
    with supervisor(tmp_path) as sup:
        assert json.loads((sup.private / "run-state.json").read_text())["calls"] == []


def test_a_call_that_waited_for_a_slot_does_not_start_after_a_stop(tmp_path):
    with supervisor(tmp_path) as sup:
        sup.abort.set()
        with pytest.raises(RunnerError) as stopped:
            sup._launch(None, 1, 1)
    assert stopped.value.code == "E-STOPPED"
