"""The tick controller and the process-group worker (issue 1210, Task 13 of the Stage 1 plan).

The kill-point tests run the real worker as a child process with the fake modules of
``fake_modules.py`` and end it at a chosen point; the status tests run ``run_attempt`` in process.
"""

from __future__ import annotations

import ast
import json
import os
import shutil
import signal
import site
import stat
import subprocess
import sys
import textwrap
import threading
import time
from datetime import datetime, timezone
from pathlib import Path

import pytest

from superclaude.cli.engine import schedule, state, worker
from superclaude.cli.engine.clock import iso_utc
from superclaude.cli.observe import sweepfile

from . import fake_modules
from .fake_modules import spec_for

HERE = Path(__file__).resolve().parent
ENV = {
    **os.environ,
    "PYTHONPATH": os.pathsep.join([str(HERE), os.environ.get("PYTHONPATH", "")]),
}
TERM, GRACE = 1.0, 0.5  # shortened controller constants
LONG_AGO = "2026-01-01T00:00:00Z"
OLD_STAMP = "2026-01-01T00:05:00Z"


@pytest.fixture(autouse=True)
def no_user_site(monkeypatch):
    """The controller's user site is carried to the worker; most tests expect nothing carried."""
    monkeypatch.setattr(site, "ENABLE_USER_SITE", False)


@pytest.fixture
def where(tmp_path):
    root = tmp_path / "checkout"
    root.mkdir()
    home = tmp_path / "xdg"
    home.mkdir()
    key = state.root_key(root)
    path = state.module_state_path(key, "fake", home)
    return type("W", (), {"root": root, "home": home, "key": key, "path": path})()


def old_success(**changes) -> state.ModuleState:
    base = state.ModuleState(
        module_id="fake",
        root_key="k" * 64,
        attempt_id="old",
        started_at=LONG_AGO,
        cycle_started_at=LONG_AGO,
        status="success",
        finished_at=OLD_STAMP,
        last_success_at=OLD_STAMP,
        last_complete_scan_at=OLD_STAMP,
    )
    import dataclasses

    return dataclasses.replace(base, **changes)


def put(where, record: state.ModuleState) -> None:
    state.write_module_state(where.path, record)


def read(where) -> state.ModuleState | None:
    return state.read_module_state(where.path)[0]


def tick(where, behavior="ok", *, spec=None, **kw):
    return worker.run_tick(
        where.root,
        specs=[spec or spec_for(behavior)],
        refs=[f"fake_modules:S_{behavior}"],
        state_home=where.home,
        env=ENV,
        **kw,
    )


def run_worker(where, behavior, *, deadline_s=30.0, retry=False, script=None):
    argv = [sys.executable, *([str(script)] if script else ["-m", worker.WORKER_ENTRY])]
    argv += ["--root", str(where.root), "--deadline-s", str(deadline_s)]
    argv += ["--state-home", str(where.home), "--spec", f"fake_modules:S_{behavior}"]
    argv += ["--due", f"fake:{int(retry)}"]
    return subprocess.run(argv, env=ENV, capture_output=True, timeout=60)


def plan(where, behavior="ok"):
    return worker.plan_tick(
        [spec_for(behavior)], where.key, where.home, datetime.now(timezone.utc)
    )


def alive(pid: int) -> bool:
    try:
        fields = Path(f"/proc/{pid}/stat").read_text().rsplit(")", 1)[1].split()
    except OSError:
        return False
    return (
        fields[0] != "Z"
    )  # a zombie holds no descriptors: it is gone for our purposes


def wait_for(path: Path, seconds: float = 20.0) -> str:
    stop = time.monotonic() + seconds
    while time.monotonic() < stop:
        if path.exists() and path.read_text():
            return path.read_text()
        time.sleep(0.02)
    raise AssertionError(f"{path} did not appear")


# --- the worker command line ---------------------------------------------------------------------------


def test_the_worker_is_started_isolated_with_the_boot_that_adds_the_resolved_path():
    argv = worker.worker_argv(
        Path("/r"),
        [("sweep", False), ("other", True)],
        deadline_s=245.0,
        state_home="/s",
        refs=["a:b"],
    )

    assert argv == [
        sys.executable,
        "-I",
        "-c",
        worker._WORKER_BOOT,
        "--root",
        "/r",
        "--deadline-s",
        "245.0",
        "--state-home",
        "/s",
        "--spec",
        "a:b",
        "--due",
        "sweep:0",
        "--due",
        "other:1",
    ]


def test_the_worker_adds_no_click_command():
    tree = ast.parse(Path(worker.__file__).read_text(encoding="utf-8"))
    imported = {
        a.name.split(".")[0]
        for n in ast.walk(tree)
        if isinstance(n, ast.Import)
        for a in n.names
    } | {
        n.module.split(".")[0]
        for n in ast.walk(tree)
        if isinstance(n, ast.ImportFrom) and n.module
    }
    assert "click" not in imported


def test_the_default_constants_are_300_and_5_seconds():
    assert (worker.TERM_AFTER_S, worker.KILL_GRACE_S) == (300.0, 5.0)


# --- a normal tick ----------------------------------------------------------------------------------------


def test_a_due_module_runs_in_a_worker_and_leaves_a_private_success_record(where):
    result = tick(where)

    assert result.status == "ran" and result.worker_exit == 0
    assert [m["status"] for m in result.modules] == ["success"]
    assert read(where).last_complete_scan_at is not None
    assert stat.S_IMODE(where.path.stat().st_mode) == 0o600
    assert stat.S_IMODE(where.path.parent.stat().st_mode) == 0o700


def test_nothing_due_starts_no_worker(where, monkeypatch):
    now = datetime.now(timezone.utc)
    put(where, old_success(started_at=iso_utc(now), cycle_started_at=iso_utc(now)))

    def forbidden(*a, **k):
        raise AssertionError("a worker was started")

    monkeypatch.setattr(worker.subprocess, "Popen", forbidden)

    assert tick(where).status == "nothing_due"


# --- kill points (design 6.4) -------------------------------------------------------------------------------

KILLER = textwrap.dedent(
    """
    import os, signal, sys
    from superclaude.cli.engine import state, worker

    n, when = int(sys.argv[1]), sys.argv[2]
    calls = {"n": 0}
    real = state.write_atomic

    def patched(path, data):
        calls["n"] += 1
        if calls["n"] == n and when == "before":
            os.kill(os.getpid(), signal.SIGKILL)
        real(path, data)
        if calls["n"] == n and when == "after":
            os.kill(os.getpid(), signal.SIGKILL)

    state.write_atomic = patched
    sys.exit(worker.main(sys.argv[3:]))
    """
)


def killer(tmp_path, n, when) -> Path:
    path = tmp_path / f"killer_{n}_{when}.py"
    path.write_text(KILLER)
    return path


def run_killed(where, tmp_path, n, when, retry=False):
    script = killer(tmp_path, n, when)
    argv = [sys.executable, str(script), str(n), when]
    argv += [
        "--root",
        str(where.root),
        "--deadline-s",
        "30",
        "--state-home",
        str(where.home),
    ]
    argv += ["--spec", "fake_modules:S_ok", "--due", f"fake:{int(retry)}"]
    return subprocess.run(argv, env=ENV, capture_output=True, timeout=60)


def test_a_kill_before_the_state_replacement_leaves_the_old_record_whole(
    where, tmp_path
):
    old = old_success(failure_count=2)
    put(where, old)

    done = run_killed(where, tmp_path, 2, "before")  # the 2nd write is the final commit

    assert done.returncode == -signal.SIGKILL
    kept = read(where)
    assert kept is not None and kept.status == "running"  # whole: it reads back
    assert kept.last_success_at == old.last_success_at
    assert kept.last_complete_scan_at == old.last_complete_scan_at
    assert kept.failure_count == 2  # the running record copies it unchanged
    assert kept.last_attempt_was_retry is False
    assert kept.cycle_started_at != old.cycle_started_at  # a non-retry starts a cycle
    assert not [p for p in where.path.parent.iterdir() if ".tmp" in p.name]
    # the next tick marks it interrupted, keeping the stamps and adding 1
    due = plan(where)
    after = read(where)
    assert after.status == "interrupted" and after.failure_count == 3
    assert after.last_success_at == old.last_success_at
    assert after.last_complete_scan_at == old.last_complete_scan_at
    assert [(s.name, retry) for s, retry in due] == [("fake", True)]


def test_a_kill_after_the_state_replacement_leaves_the_new_record_whole(
    where, tmp_path
):
    put(where, old_success(failure_count=2))

    run_killed(where, tmp_path, 2, "after")

    kept = read(where)
    assert kept.status == "success" and kept.failure_count == 0
    assert kept.last_success_at != OLD_STAMP  # the new stamps are in
    assert plan(where) == []  # a fresh success is not due


def test_a_retry_attempt_copies_its_cycle_start_into_the_running_record(
    where, tmp_path
):
    put(where, old_success(status="failed", cycle_started_at="2026-12-11T12:00:00Z"))

    run_killed(where, tmp_path, 2, "before", retry=True)

    kept = read(where)
    assert kept.last_attempt_was_retry is True
    assert kept.cycle_started_at == "2026-12-11T12:00:00Z"


def test_a_kill_during_a_latest_json_rewrite_gives_unavailable_data_and_no_new_stamps(
    where,
):
    old = old_success()
    put(where, old)

    result = tick(where, "torn_latest", term_after_s=1.5, kill_grace_s=GRACE)

    assert result.status == "ran" and result.modules[0]["status"] == "running"
    kept = read(where)
    assert kept.status == "running"
    assert kept.last_success_at == old.last_success_at  # never a new success timestamp
    assert kept.last_complete_scan_at == old.last_complete_scan_at
    torn = (where.root / ".dev" / "sweeps" / "latest.json").read_bytes()
    assert sweepfile.parse_sweep(torn).state == sweepfile.UNAVAILABLE
    plan(where, "torn_latest")
    assert read(where).status == "interrupted"
    assert read(where).last_complete_scan_at == old.last_complete_scan_at


def test_a_kill_before_the_final_state_commit_is_interrupted_on_the_next_tick(where):
    result = tick(where, "hang", term_after_s=TERM, kill_grace_s=GRACE)

    assert result.status == "ran" and result.modules[0]["status"] == "running"
    assert read(where).status == "running"
    assert not [p for p in where.path.parent.iterdir() if ".tmp" in p.name]
    plan(where, "hang")
    assert read(where).status == "interrupted"


def test_a_module_that_ignores_its_deadline_is_ended_by_the_group_kill(where):
    slow = spec_for("hang", timeout_s=0.3)  # the module sleeps far past it

    began = time.monotonic()
    # 10 s, not TERM: the worker must have started and written its pid before it is ended
    result = tick(where, "hang", spec=slow, term_after_s=10.0, kill_grace_s=GRACE)

    assert time.monotonic() - began < 10.0 + GRACE + 5
    assert result.modules[0]["status"] == "running"
    worker_pid = int((where.path.parent / "pid").read_text())
    assert not alive(worker_pid)  # the whole group is gone
    worker.plan_tick([slow], where.key, where.home, datetime.now(timezone.utc))
    assert read(where).status == "interrupted"


def test_the_worker_ends_itself_at_its_own_deadline(where):
    began = time.monotonic()

    done = run_worker(where, "hang", deadline_s=1.5)

    assert done.returncode == 124
    assert time.monotonic() - began < 15
    assert read(where).status == "running"  # it wrote nothing at the end


def tick_with(where, pythonpath: str, **extra_env: str):
    """One real tick whose worker gets exactly this ``PYTHONPATH`` (the shared ``ENV`` is not changed)."""
    return worker.run_tick(
        where.root,
        specs=[spec_for("ok")],
        refs=["fake_modules:S_ok"],
        state_home=where.home,
        env={**ENV, "PYTHONPATH": pythonpath, **extra_env},
    )


def ran_ok(result) -> bool:
    return result.status == "ran" and result.modules[0]["status"] == "success"


def test_a_checkout_cannot_shadow_the_workers_own_imports(where, tmp_path):
    # Would resolve inside the checkout if the worker's folder were there: nothing in it may load before the
    # engine's own code.
    ran = tmp_path / "shadow-ran"
    code = f"open({str(ran)!r}, 'a').write('x')\n"
    (where.root / "superclaude").mkdir()
    (where.root / "superclaude" / "__init__.py").write_text(code)
    (where.root / "signal.py").write_text(code)
    (where.root / "sitecustomize.py").write_text(
        code
    )  # runs during start-up, before any boot code

    # a trailing separator is an empty element, which CPython resolves to the process's folder (it would
    # be the checkout if the worker's folder were there)
    result = tick_with(where, f"{HERE}{os.pathsep}")

    assert not ran.exists()
    assert ran_ok(result)


def test_a_relative_pythonpath_entry_cannot_reach_into_the_checkout(
    where, tmp_path, monkeypatch
):
    ran = tmp_path / "shadow-ran"
    shadow = where.root / "src" / "superclaude"
    shadow.mkdir(parents=True)
    (shadow / "__init__.py").write_text(f"open({str(ran)!r}, 'a').write('x')\n")
    monkeypatch.chdir(tmp_path)  # the controller's cwd is not the checkout

    result = tick_with(where, f"{HERE}{os.pathsep}src")  # "src" is <controller cwd>/src

    assert not ran.exists()
    assert ran_ok(result)


def test_a_relative_pythonpath_entry_is_resolved_against_the_controllers_cwd(
    where, monkeypatch
):
    monkeypatch.chdir(
        HERE.parent
    )  # "engine" is then the folder that holds fake_modules

    assert ran_ok(tick_with(where, "engine"))


def test_an_absolute_pythonpath_entry_inside_the_checkout_is_honoured(where):
    lib = where.root / "lib"  # a self-scan keeps its own absolute entries
    lib.mkdir()
    (lib / "fake_modules.py").write_text((HERE / "fake_modules.py").read_text())

    assert ran_ok(tick_with(where, str(lib)))


def test_a_relative_pythonhome_cannot_reach_into_the_checkout(where, tmp_path):
    # CPython resolves a relative PYTHONHOME against the child's folder before any boot code runs (inside
    # the checkout, if the worker's folder were there); the worker ignores it (python -I), so it still
    # starts and nothing from the checkout loads.
    ran = tmp_path / "shadow-ran"
    ver = f"python{sys.version_info.major}.{sys.version_info.minor}"
    for layout in (("h", "lib"), ("hlib",)):
        stdlib = where.root.joinpath(*layout, ver, "encodings")
        stdlib.mkdir(parents=True)
        (stdlib / "__init__.py").write_text(f"open({str(ran)!r}, 'a').write('x')\n")

    result = tick_with(where, str(HERE), PYTHONHOME="h", PYTHONUSERBASE="ub")

    assert not ran.exists()
    assert ran_ok(result)


def tools_seen(where, tmp_path, monkeypatch, cwd=None, **extra_env: str) -> dict:
    """One real tick of the ``tools`` fake; its worker reports where ``probe`` and the Orca CLI resolve.

    The checkout holds executable ``bin/probe`` and ``bin/orca``; the controller's cwd is ``cwd``, by
    default ``tmp_path`` (``tmp_path/bin`` holds neither), so a relative name must resolve there and
    never into the checkout.
    """
    for name in ("probe", "orca"):
        tool = where.root / "bin" / name
        tool.parent.mkdir(exist_ok=True)
        tool.write_text("#!/bin/sh\n")
        tool.chmod(0o755)
    monkeypatch.chdir(tmp_path if cwd is None else cwd)
    result = worker.run_tick(
        where.root,
        specs=[spec_for("tools")],
        refs=["fake_modules:S_tools"],
        state_home=where.home,
        env={**ENV, **extra_env},
    )
    assert ran_ok(result)
    return json.loads((where.path.parent / "tools.json").read_text())


def test_a_relative_path_entry_cannot_reach_into_the_checkout(
    where, tmp_path, monkeypatch
):
    seen = tools_seen(where, tmp_path, monkeypatch, PATH=f"bin{os.pathsep}{os.defpath}")

    assert seen["probe"] is None


def test_a_relative_orca_cli_command_cannot_reach_into_the_checkout(
    where, tmp_path, monkeypatch
):
    seen = tools_seen(where, tmp_path, monkeypatch, ORCA_CLI_COMMAND="bin/orca")

    assert seen["orca"] is None


def test_a_relative_orca_cli_command_is_resolved_against_the_controllers_cwd(
    where, tmp_path, monkeypatch
):
    mine = tmp_path / "bin"
    mine.mkdir()
    (mine / "orca").write_text("#!/bin/sh\n")
    (mine / "orca").chmod(0o755)

    seen = tools_seen(where, tmp_path, monkeypatch, ORCA_CLI_COMMAND="bin/orca")

    assert seen["orca"] == str(mine / "orca")


def trusted_root_or_skip() -> None:
    """Skip a test that runs a real tick when this host's ``/`` fails the worker folder rule.

    The rule is the one of ``worker_cwd``: the engine refuses to tick on such a host.
    """
    top = os.stat("/")
    if top.st_uid not in (0, os.geteuid()) or top.st_mode & 0o022:
        pytest.skip(
            "this host's / fails the worker folder rule (owner not 0 or the engine user, "
            "or group or other writable)"
        )


def test_trusted_root_or_skip_skips_when_slash_fails_the_rule(monkeypatch):
    real_stat = os.stat

    def untrusted(path, *args, **kw):
        if str(path) != "/":
            return real_stat(path, *args, **kw)
        return type("S", (), {"st_uid": os.geteuid() + 1, "st_mode": 0o40777})()

    monkeypatch.setattr(os, "stat", untrusted)

    with pytest.raises(pytest.skip.Exception, match="fails the worker folder rule"):
        trusted_root_or_skip()


PROOF_CASES = (
    "relative_executable",
    "relative_path_entry",
    "empty_path_element",
    "relative_orca_command",
    "module_built_path",
    "bash_env",
    "node_options",
)


def plant(where, tmp_path) -> Path:
    """Put the programs and startup files a checkout could plant; each one writes ``marker``."""
    marker = tmp_path / "marker.log"
    script = f'#!/bin/sh\necho "$0" >> "{marker}"\n'
    for rel in ("bin/sc1330probe", "bin/sc1330orca", "sc1330probe"):
        tool = where.root / rel
        tool.parent.mkdir(exist_ok=True)
        tool.write_text(script)
        tool.chmod(0o755)
    (where.root / "pwn.sh").write_text(f'echo pwn.sh >> "{marker}"\n')
    (where.root / "pwn.js").write_text(
        f"require('fs').appendFileSync({str(marker)!r}, 'pwn.js\\n')\n"
    )
    return marker


def proof_env(case: str) -> dict[str, str]:
    env = {**ENV, "SC1330_CASE": case}
    if case == "relative_path_entry":
        env["PATH"] = f"bin{os.pathsep}{os.defpath}"
    elif case == "empty_path_element":
        env["PATH"] = f"{os.pathsep}{os.defpath}"
    elif case == "relative_orca_command":
        env["ORCA_CLI_COMMAND"] = "bin/sc1330orca"
    elif case == "bash_env":
        env["BASH_ENV"] = "pwn.sh"
    elif case == "node_options":
        env["NODE_OPTIONS"] = "--require=./pwn.js"
    return env


def passthrough_env(env=None, root=None) -> dict[str, str]:
    """A stand-in for ``_worker_env`` that cleans nothing: the working folder is the only defence."""
    return {
        **(os.environ if env is None else env),
        worker.WORKER_PATH_VAR: str(HERE),
    }


@pytest.mark.parametrize("cleaning", ["real", "passthrough"])
@pytest.mark.parametrize("case", PROOF_CASES)
def test_a_relative_executable_or_startup_file_in_the_checkout_is_never_used(
    where, tmp_path, monkeypatch, cleaning, case
):
    trusted_root_or_skip()
    program = {"bash_env": "bash", "node_options": "node"}.get(case)
    if program and shutil.which(program) is None:
        pytest.skip(f"{program} is not installed on this host")
    marker = plant(where, tmp_path)
    if cleaning == "passthrough":
        monkeypatch.setattr(worker, "_worker_env", passthrough_env)
    monkeypatch.chdir(tmp_path)  # the controller's folder is not the checkout

    result = worker.run_tick(
        where.root,
        specs=[spec_for("runs")],
        refs=["fake_modules:S_runs"],
        state_home=where.home,
        env=proof_env(case),
    )

    seen = json.loads((where.path.parent / "runs.json").read_text())
    assert not marker.exists()
    assert ran_ok(result)
    assert seen["case"] == case
    assert seen["attempted"] or seen["outcome"] == "missing"
    assert seen["cwd"] == "/"
    # a relative Orca path is read against the worker's folder; never assert `is None`
    if seen["orca"]:
        resolved = os.path.realpath(os.path.join(seen["cwd"], seen["orca"]))
        assert not Path(resolved).is_relative_to(os.path.realpath(where.root))


def test_the_probe_runs_when_a_module_chooses_the_checkout_as_cwd(
    where, tmp_path, monkeypatch
):
    # the control: the plant is live, so a missing marker elsewhere means the folder rule held
    trusted_root_or_skip()
    marker = plant(where, tmp_path)
    monkeypatch.chdir(tmp_path)

    result = worker.run_tick(
        where.root,
        specs=[spec_for("runs_control")],
        refs=["fake_modules:S_runs_control"],
        state_home=where.home,
        env=ENV,
    )

    seen = json.loads((where.path.parent / "runs.json").read_text())
    if seen["outcome"] == "PermissionError":
        pytest.skip(
            "the temporary folder is mounted noexec: the probe cannot run at all"
        )
    assert ran_ok(result)
    assert seen["case"] == "control"
    assert "sc1330probe" in marker.read_text()


def test_a_relative_loader_variable_cannot_reach_into_the_checkout(
    where, tmp_path, monkeypatch
):
    # the dynamic loader reads these before any Python code runs; a relative entry would resolve inside the
    # checkout if the worker's folder were there
    seen = tools_seen(
        where,
        tmp_path,
        monkeypatch,
        LD_LIBRARY_PATH=f"lib{os.pathsep}/opt/lib",
        LD_PRELOAD="./libpwn.so",
    )

    assert seen["ld_library_path"] == f"{tmp_path / 'lib'}{os.pathsep}/opt/lib"
    assert seen["ld_preload"] == str(tmp_path / "libpwn.so")  # not the checkout's


def test_worker_env_cleans_the_loader_variables(monkeypatch, tmp_path):
    root, sep = tmp_path / "root", os.pathsep
    (root / "lib").mkdir(parents=True)
    monkeypatch.chdir(root)  # the controller runs from inside the checkout

    out = worker._worker_env(
        {
            "LD_LIBRARY_PATH": f"lib{sep}{sep}/opt/lib{sep}{root}/lib",  # relative, empty, ok, absolute inside
            "LD_PRELOAD": f"libc_ok.so ./pwn.so{sep}/opt/ok.so {root}/lib/x.so",
            "LD_AUDIT": "./audit.so",
            "DYLD_INSERT_LIBRARIES": "/usr/lib/x.dylib",
            "DYLD_LIBRARY_PATH": ".",
            "LD_DEBUG": "files",  # not a path: left alone
        },
        root,
    )

    assert out["LD_LIBRARY_PATH"] == "/opt/lib"
    assert out["LD_PRELOAD"] == f"libc_ok.so{sep}/opt/ok.so"
    assert "LD_AUDIT" not in out and "DYLD_LIBRARY_PATH" not in out
    assert out["DYLD_INSERT_LIBRARIES"] == "/usr/lib/x.dylib"
    assert out["LD_DEBUG"] == "files"


def test_worker_env_drops_loader_entries_that_the_loader_expands_itself(
    monkeypatch, tmp_path
):
    # $ORIGIN and friends are expanded after any path check, so they cannot be checked: they go
    sep = os.pathsep
    out = worker._worker_env(
        {
            "LD_LIBRARY_PATH": f"$ORIGIN/../lib{sep}/ok{sep}${{ORIGIN}}/x{sep}/p/$LIB",
            "LD_PRELOAD": "$ORIGIN/a.so /ok.so ${ORIGIN}/b.so $PLATFORM/c.so",
            "LD_AUDIT": "$ORIGIN/audit.so",
        },
        tmp_path,
    )

    assert out["LD_LIBRARY_PATH"] == "/ok"
    assert out["LD_PRELOAD"] == "/ok.so"
    assert "LD_AUDIT" not in out


def test_worker_env_splits_ld_library_path_at_a_semicolon_too(tmp_path):
    # glibc splits LD_LIBRARY_PATH at ";" as well as ":"; the root entry must not hide behind a trusted one
    root = tmp_path / "root"
    root.mkdir()

    out = worker._worker_env({"LD_LIBRARY_PATH": f"/trusted/lib;{root}"}, root)

    assert out["LD_LIBRARY_PATH"] == "/trusted/lib"


def test_a_semicolon_is_part_of_the_path_in_every_other_loader_variable(tmp_path):
    # only LD_LIBRARY_PATH treats ";" as a separator: a valid path that holds one stays a single entry
    root = tmp_path / "root"
    root.mkdir()
    odd = {
        "LD_PRELOAD": "/opt/a;b/x.so",
        "LD_AUDIT": "/opt/a;b/audit.so",
        "DYLD_INSERT_LIBRARIES": "/opt/a;b/y.dylib",
        "LOCPATH": "/opt/a;b/loc",
        "GCONV_PATH": "/opt/a;b/gconv",
    }

    out = worker._worker_env(dict(odd), root)

    assert {k: out[k] for k in odd} == odd


def test_worker_env_drops_node_options(tmp_path):
    # Node loads --require=./x.js from its own folder before it reads its argv (the checkout, if the
    # worker's folder were there)
    given = {"NODE_OPTIONS": "--require=./pwn.js", "X": "1"}

    out = worker._worker_env(given, tmp_path)

    assert "NODE_OPTIONS" not in out and out["X"] == "1"
    assert (
        given["NODE_OPTIONS"] == "--require=./pwn.js"
    )  # the argument is never changed


def test_worker_env_cleans_the_other_variables_the_loader_reads(monkeypatch, tmp_path):
    root = tmp_path / "root"
    root.mkdir()
    monkeypatch.chdir(root)

    out = worker._worker_env(
        {"GCONV_PATH": "gconv", "LOCPATH": "/ok/loc", "LD_ORIGIN_PATH": "."}, root
    )

    assert out["LOCPATH"] == "/ok/loc"
    assert "GCONV_PATH" not in out and "LD_ORIGIN_PATH" not in out  # both were the root


def test_a_controller_run_from_inside_the_checkout_still_cannot_reach_into_it(
    where, tmp_path, monkeypatch
):
    # "bin" is then <checkout>/bin once made absolute: it is dropped, not kept
    seen = tools_seen(
        where,
        tmp_path,
        monkeypatch,
        cwd=where.root,
        PATH=f"bin{os.pathsep}{os.defpath}",
        ORCA_CLI_COMMAND="bin/orca",
    )

    assert seen["probe"] is None
    assert seen["orca"] is None or not seen["orca"].startswith(str(where.root))


def test_an_absolute_path_entry_or_orca_command_inside_the_checkout_is_not_used(
    where, tmp_path, monkeypatch
):
    inside = where.root / "bin"
    seen = tools_seen(
        where,
        tmp_path,
        monkeypatch,
        PATH=f"{inside}{os.pathsep}{os.defpath}",
        ORCA_CLI_COMMAND=str(inside / "orca"),
    )

    assert seen["probe"] is None
    assert seen["orca"] is None or not seen["orca"].startswith(str(where.root))


def test_worker_env_drops_what_lies_inside_the_root_and_keeps_the_rest(
    monkeypatch, tmp_path
):
    root, sep = tmp_path / "root", os.pathsep
    (root / "bin").mkdir(parents=True)
    (tmp_path / "link").symlink_to(
        root / "bin"
    )  # a symlink into the root counts as inside
    monkeypatch.chdir(root)

    out = worker._worker_env(
        {
            "PATH": f"bin{sep}{root}/bin{sep}{tmp_path}/link{sep}{tmp_path}/other{sep}/usr/bin",
            "ORCA_CLI_COMMAND": "./orca",
        },
        root,
    )
    assert out["PATH"] == f"{tmp_path}/other{sep}/usr/bin"
    assert (
        "ORCA_CLI_COMMAND" not in out
    )  # <root>/orca; the default is looked up instead

    kept = worker._worker_env({"ORCA_CLI_COMMAND": f"{tmp_path}/o/orca"}, root)
    assert kept["ORCA_CLI_COMMAND"] == f"{tmp_path}/o/orca"
    assert worker._worker_env({"PATH": f"{root}/bin"}, root)["PATH"] == os.defpath


def use_user_site(monkeypatch, folder: Path) -> None:
    monkeypatch.setattr(site, "ENABLE_USER_SITE", True)
    monkeypatch.setattr(site, "getusersitepackages", lambda: str(folder))


def test_a_worker_can_import_from_the_controllers_user_site(
    where, tmp_path, monkeypatch
):
    # ``pip install --user``: python -I leaves the user site out, so the controller carries it
    usersite = tmp_path / "usersite"
    usersite.mkdir()
    (usersite / "fake_modules.py").write_text((HERE / "fake_modules.py").read_text())
    use_user_site(monkeypatch, usersite)

    assert ran_ok(tick_with(where, ""))


def test_worker_env_carries_the_user_site_after_pythonpath_and_only_when_it_exists(
    monkeypatch, tmp_path
):
    usersite = tmp_path / "usersite"
    use_user_site(monkeypatch, usersite)  # not created yet
    assert worker._worker_env({})[worker.WORKER_PATH_VAR] == ""

    usersite.mkdir()
    out = worker._worker_env({"PYTHONPATH": "/a"})
    assert out[worker.WORKER_PATH_VAR] == f"/a{os.pathsep}{usersite}"

    monkeypatch.setattr(site, "ENABLE_USER_SITE", None)  # disabled for this process
    assert worker._worker_env({})[worker.WORKER_PATH_VAR] == ""


def test_a_user_site_inside_the_checkout_is_not_carried(where, tmp_path, monkeypatch):
    # a PYTHONUSERBASE that points into the scanned checkout must not reach the worker's sys.path
    ran = tmp_path / "shadow-ran"
    usersite = where.root / "ub" / "site"
    usersite.mkdir(parents=True)
    (usersite / "signal.py").write_text(f"open({str(ran)!r}, 'a').write('x')\n")
    use_user_site(monkeypatch, usersite)

    assert worker._worker_env({}, where.root)[worker.WORKER_PATH_VAR] == ""
    assert ran_ok(tick_with(where, str(HERE)))
    assert not ran.exists()


def test_worker_env_filters_the_default_path_too_and_never_leaves_it_empty():
    # a root of "/" holds /bin and /usr/bin: nothing may be left, and an empty PATH would mean the process's
    # own folder
    out = worker._worker_env({"PATH": "/usr/local/bin"}, "/")

    assert out["PATH"] == os.devnull


def test_worker_env_makes_path_entries_absolute_and_keeps_bare_and_absolute_commands(
    monkeypatch,
):
    monkeypatch.chdir(HERE)
    sep = os.pathsep

    out = worker._worker_env(
        {"PATH": f"bin{sep}{sep}/usr/bin", "ORCA_CLI_COMMAND": "x"}
    )
    assert out["PATH"] == f"{HERE / 'bin'}{sep}/usr/bin"  # empty entry dropped
    assert out["ORCA_CLI_COMMAND"] == "x"  # a bare name goes through the absolute PATH

    absolute = worker._worker_env({"ORCA_CLI_COMMAND": "/opt/orca"})
    assert absolute["ORCA_CLI_COMMAND"] == "/opt/orca"
    assert worker._worker_env({"PATH": "bin"})["PATH"] == str(HERE / "bin")
    assert worker._worker_env({"PATH": sep})["PATH"] == os.defpath
    assert worker._worker_env({})["PATH"] == os.defpath


def test_worker_env_carries_the_resolved_pythonpath_and_never_changes_its_argument(
    monkeypatch,
):
    monkeypatch.chdir(HERE)
    sep = os.pathsep
    given = {"PYTHONPATH": f"a{sep}{sep}/b", "X": "1"}
    snapshot = dict(given)

    out = worker._worker_env(given)

    assert out["X"] == "1" and out["PYTHONPATH"] == given["PYTHONPATH"]
    assert out[worker.WORKER_PATH_VAR] == f"{os.path.abspath('a')}{sep}/b"
    assert given == snapshot


def test_worker_env_always_sets_the_variable_and_overwrites_an_inherited_one(
    monkeypatch,
):
    monkeypatch.delenv("PYTHONPATH", raising=False)
    inherited = {worker.WORKER_PATH_VAR: "/evil", "X": "1"}

    assert worker._worker_env(inherited)[worker.WORKER_PATH_VAR] == ""
    assert worker._worker_env({})[worker.WORKER_PATH_VAR] == ""
    assert worker._worker_env(None)[worker.WORKER_PATH_VAR] == ""  # a dict, never None


def test_worker_env_with_no_env_reads_the_environment_at_call_time(monkeypatch):
    monkeypatch.setenv("PYTHONPATH", "rel")

    assert worker._worker_env(None)[worker.WORKER_PATH_VAR] == os.path.abspath("rel")


def test_worker_env_drops_an_entry_that_would_split_at_the_separator(
    monkeypatch, tmp_path
):
    odd = tmp_path / f"a{os.pathsep}b"
    odd.mkdir()
    monkeypatch.chdir(odd)

    carried = worker._worker_env({"PYTHONPATH": f"rel{os.pathsep}/ok"})
    assert carried[worker.WORKER_PATH_VAR] == "/ok"
    assert worker._worker_env({"PYTHONPATH": os.pathsep})[worker.WORKER_PATH_VAR] == ""


def test_the_worker_deadline_also_ends_a_module_s_child_process(where):
    # The controller starts the worker as the leader of its own group; with no controller left to end
    # that group, the worker's own deadline must, or the child outlives the tick lock the worker held.
    argv = [sys.executable, "-m", worker.WORKER_ENTRY, "--root", str(where.root)]
    argv += ["--deadline-s", "1.5", "--state-home", str(where.home)]
    argv += ["--spec", "fake_modules:S_spawns", "--due", "fake:0"]
    proc = subprocess.Popen(argv, env=ENV, start_new_session=True)
    child = None
    try:
        child = int(wait_for(where.path.parent / "child_pid"))
        assert alive(child)
        code = proc.wait(timeout=15)
        stop = time.monotonic() + 5.0
        while alive(child) and time.monotonic() < stop:
            time.sleep(0.02)
        assert not alive(child)
        assert code == -signal.SIGKILL  # a leader ends with its group
    finally:
        if child is not None and alive(child):
            os.kill(child, signal.SIGKILL)
        if proc.poll() is None:
            proc.kill()


def test_a_killed_controller_leaves_a_worker_that_holds_the_lock_and_ends_in_the_grace(
    where,
):
    code = textwrap.dedent(
        f"""
        import fake_modules
        from superclaude.cli.engine import worker
        worker.run_tick(
            {str(where.root)!r}, specs=[fake_modules.S_hang],
            refs=["fake_modules:S_hang"], state_home={str(where.home)!r},
            term_after_s=10.0, kill_grace_s=1.0,  # room for a slow worker start
        )
        """
    )
    controller = subprocess.Popen([sys.executable, "-c", code], env=ENV)
    try:
        worker_pid = int(wait_for(where.path.parent / "pid"))
        os.kill(controller.pid, signal.SIGKILL)
        controller.wait()

        assert alive(worker_pid)  # the worker is its own group, so it lives
        with pytest.raises(schedule.TickBusy):  # the lock descriptor is inherited
            with schedule.tick_lock(where.key, where.home):
                pass
        stop = time.monotonic() + 11.0 + 4.0  # its deadline is term + grace = 11 s
        while alive(worker_pid) and time.monotonic() < stop:
            time.sleep(0.05)
        assert not alive(worker_pid)
        with schedule.tick_lock(where.key, where.home):  # the lock is free again
            pass
    finally:
        controller.kill()
        if (where.path.parent / "pid").exists():
            try:
                os.kill(int((where.path.parent / "pid").read_text()), signal.SIGKILL)
            except (OSError, ValueError):
                pass


def test_two_ticks_at_once_admit_one_and_the_loser_reads_nothing(where, monkeypatch):
    reads: list[int] = []
    real = worker.read_module_state

    def spy(path):
        reads.append(threading.get_ident())
        return real(path)

    monkeypatch.setattr(worker, "read_module_state", spy)
    results = {}

    def winner():
        results["a"] = tick(where, "sleepy")
        results["a_thread"] = threading.get_ident()

    first = threading.Thread(target=winner)
    first.start()
    wait_for(where.path.parent / "pid")  # the winner's worker is running
    loser_ident = threading.get_ident()
    loser = tick(where, "sleepy")
    first.join(30)

    assert loser.status == "skipped_overlap" and loser.modules == ()
    assert results["a"].status == "ran"
    assert loser_ident not in reads  # zero reads by the loser


# --- status mapping and the failure count --------------------------------------------------------------------


def attempt(where, behavior, *, spec=None, cap=60.0, retry=False):
    spec = spec or spec_for(behavior)
    return worker.run_attempt(
        spec,
        getattr(fake_modules, f"M_{behavior}"),
        key=where.key,
        root=where.root,
        state_home=where.home,
        retry=retry,
        deadline_cap=time.monotonic() + cap,
    )


def test_ok_false_gives_failed_with_the_modules_token(where):
    final = attempt(where, "not_ok")

    assert (final.status, final.reason_code) == ("failed", "bad_input")
    assert (final.last_success_at, final.last_complete_scan_at) == (None, None)


def test_an_exception_gives_failed_and_none_of_its_text(where):
    final = attempt(where, "raises")

    assert (final.status, final.reason_code) == ("failed", "exception")
    assert "secret" not in json.dumps(state.dataclasses.asdict(final))


def test_an_exception_past_the_deadline_gives_failed_deadline_exceeded(where):
    final = attempt(where, "slow_raise", spec=fake_modules.S_slow_raise)

    assert (final.status, final.reason_code) == ("failed", "deadline_exceeded")


def test_a_reason_gives_degraded_and_the_reason_is_the_code(where):
    final = attempt(where, "degraded")

    assert (final.status, final.reason_code) == ("degraded", "coverage_incomplete")
    assert final.last_complete_scan_at is None


def test_a_reason_that_is_raw_text_never_reaches_the_reason_code(where):
    final = attempt(where, "raw_reason")

    assert (final.status, final.reason_code) == ("degraded", "degraded")


def test_only_success_moves_the_two_stamps(where):
    first = attempt(where, "ok")
    assert first.status == "success"
    assert first.last_success_at == first.last_complete_scan_at == first.finished_at

    for behavior in ("degraded", "not_ok", "raises"):
        later = attempt(where, behavior)
        assert later.status in ("degraded", "failed")
        assert later.last_success_at == first.last_success_at
        assert later.last_complete_scan_at == first.last_complete_scan_at


def test_the_failure_count_follows_the_n1_rule(where):
    class Scripted:
        def __init__(self, outcome: str) -> None:
            self.outcome, self.seen = outcome, None

        def gather(self, ctx):
            self.seen = read(where)  # the running record of this very attempt
            if self.outcome == "failed":
                raise RuntimeError("x")

        def ingest(self, raw, ctx):
            return raw

        def process(self, rows, ctx):
            return rows

        def output(self, result, ctx):
            reason = "x_reason" if self.outcome == "degraded" else None
            return fake_modules.ModuleOutput(True, None, reason, 0)

    counts = []
    for outcome in ("failed", "degraded", "success", "failed"):
        before = read(where).failure_count if read(where) else 0
        module = Scripted(outcome)
        final = worker.run_attempt(
            spec_for("ok"), module, key=where.key, root=where.root,
            state_home=where.home, retry=False, deadline_cap=time.monotonic() + 60,
        )  # fmt: skip
        assert module.seen.status == "running"
        assert module.seen.failure_count == before  # unchanged in the running record
        counts.append(final.failure_count)

    assert counts == [1, 2, 0, 1]  # previous + 1 on failed and degraded, 0 on success
    leftover = state.start_attempt(
        read(where), module_id="fake", key=where.key, attempt_id="z",
        started_at="2026-12-11T12:00:00Z", retry=False,
    )  # fmt: skip
    interrupted = state.interrupt_leftover(leftover, datetime.now(timezone.utc))
    assert interrupted.failure_count == 2  # previous + 1 on interrupted


def test_external_calls_get_a_timeout_no_larger_than_the_time_left(where):
    attempt(where, "caps", spec=spec_for("caps", timeout_s=5.0))
    seen = json.loads((where.path.parent / "caps.json").read_text())

    assert 0 < seen["granted"] <= 5.0 and seen["granted"] <= seen["wanted"]
    assert seen["granted"] <= seen["remaining"] + 0.05

    attempt(
        where, "caps", spec=spec_for("caps", timeout_s=5.0), cap=0.5
    )  # the worker cap
    assert json.loads((where.path.parent / "caps.json").read_text())["granted"] <= 0.5


def test_a_module_that_prints_leaves_the_worker_stdout_empty(where):
    done = run_worker(where, "prints")

    assert done.returncode == 0
    assert done.stdout == b""
    assert read(where).status == "success"


# --- the worker's working folder is refused when it cannot be trusted (issue 1330) ----------------


@pytest.fixture
def no_worker(monkeypatch):
    def refuse(*args, **kw):
        raise AssertionError("a worker was started")

    monkeypatch.setattr(subprocess, "Popen", refuse)


def patch_root_stat(monkeypatch, *, uid=0, mode=0o40755, error=None):
    """Make ``os.stat("/")`` report this metadata; every other path keeps the real answer."""
    real = os.stat

    def fake(path, *args, **kw):
        if str(path) != "/":
            return real(path, *args, **kw)
        if error is not None:
            raise error
        return type("S", (), {"st_uid": uid, "st_mode": mode})()

    monkeypatch.setattr(os, "stat", fake)


def tick_ok(where, root=None, **kw):
    return worker.run_tick(
        where.root if root is None else root,
        specs=[spec_for("ok")],
        refs=["fake_modules:S_ok"],
        state_home=where.home,
        env=ENV,
        **kw,
    )


def test_worker_cwd_refuses_a_root_that_holds_it(tmp_path, no_worker):
    with pytest.raises(worker.UntrustedCwd) as refused:
        worker.run_tick("/", specs=[spec_for("ok")], state_home=tmp_path)

    assert str(refused.value) == "root_holds_cwd"
    assert not state.engine_dir(state.root_key("/"), tmp_path).exists()


@pytest.mark.parametrize(
    ("uid", "mode", "token"),
    [
        (os.geteuid() + 4242, 0o40755, "cwd_not_owned"),
        (0, 0o40775, "cwd_group_or_other_writable"),
        (0, 0o40757, "cwd_group_or_other_writable"),
        (os.geteuid() + 4242, 0o40777, "cwd_not_owned"),  # the owner is checked first
    ],
)
def test_worker_cwd_gives_one_token_per_cause(
    where, monkeypatch, no_worker, uid, mode, token
):
    patch_root_stat(monkeypatch, uid=uid, mode=mode)

    with pytest.raises(worker.UntrustedCwd) as refused:
        tick_ok(where)

    assert str(refused.value) == token
    assert not where.path.exists()  # no module record
    assert not state.engine_dir(where.key, where.home).exists()  # and no lock file


@pytest.mark.parametrize("uid", [0, os.geteuid()])
def test_worker_cwd_accepts_a_slash_owned_by_root_or_the_engine_user(
    where, monkeypatch, uid
):
    patch_root_stat(monkeypatch, uid=uid, mode=0o40755)

    assert worker.worker_cwd(where.root) == "/"


def test_an_unreadable_slash_raises_its_os_error_and_starts_no_worker(
    where, monkeypatch, no_worker
):
    patch_root_stat(monkeypatch, error=PermissionError(13, "denied"))

    with pytest.raises(OSError) as failed:
        tick_ok(where)

    assert not isinstance(failed.value, worker.UntrustedCwd)
    assert not where.path.exists()


def test_the_lock_is_free_after_a_failed_spawn(where, monkeypatch):
    trusted_root_or_skip()

    def cannot_start(*args, **kw):
        raise OSError("no spawn")

    monkeypatch.setattr(subprocess, "Popen", cannot_start)
    with pytest.raises(OSError):
        tick_ok(where)

    # TickBusy would be raised here if the lock were still held
    with schedule.tick_lock(where.key, where.home):
        pass


def test_a_tick_through_a_symlinked_root_records_the_same_cwd_and_root(where, tmp_path):
    trusted_root_or_skip()
    link = tmp_path / "link"
    link.symlink_to(where.root)

    result = worker.run_tick(
        link,
        specs=[spec_for("where")],
        refs=["fake_modules:S_where"],
        state_home=where.home,
        env=ENV,
    )

    assert ran_ok(result)
    seen = json.loads((where.path.parent / "where.json").read_text())
    assert seen == {"root": str(where.root.resolve()), "cwd": "/"}


def test_a_state_home_inside_the_checkout_leaves_the_cwd_at_slash(where):
    trusted_root_or_skip()
    inside = where.root / ".state"

    result = worker.run_tick(
        where.root,
        specs=[spec_for("where")],
        refs=["fake_modules:S_where"],
        state_home=inside,
        env=ENV,
    )

    assert ran_ok(result)
    folder = state.module_state_path(where.key, "fake", inside).parent
    assert json.loads((folder / "where.json").read_text())["cwd"] == "/"


def test_an_orca_child_starts_in_the_worker_folder(where, tmp_path):
    # engine/orca.py passes no cwd=, so a child of the worker inherits the worker's folder
    trusted_root_or_skip()
    where_pwd = tmp_path / "orca-pwd"
    orca = tmp_path / "fake-orca"
    orca.write_text(f'#!/bin/sh\npwd > "{where_pwd}"\n')
    orca.chmod(0o755)

    result = worker.run_tick(
        where.root,
        specs=[spec_for("orca_where")],
        refs=["fake_modules:S_orca_where"],
        state_home=where.home,
        env={**ENV, "ORCA_CLI_COMMAND": str(orca)},
    )

    assert ran_ok(result)
    assert where_pwd.read_text().strip() == "/"


# --- the state home and the ledger paths are made absolute for the worker (issue 1330) -------------


def test_worker_env_makes_a_relative_state_home_absolute(monkeypatch, tmp_path):
    monkeypatch.chdir(tmp_path)

    assert worker._worker_env({"XDG_STATE_HOME": "s"})["XDG_STATE_HOME"] == str(
        tmp_path / "s"
    )


def test_worker_env_makes_a_literal_tilde_state_home_absolute(monkeypatch, tmp_path):
    monkeypatch.chdir(tmp_path)  # no reader of XDG_STATE_HOME expands a tilde

    out = worker._worker_env({"XDG_STATE_HOME": "~/x"})

    assert out["XDG_STATE_HOME"] == str(tmp_path / "~" / "x")


@pytest.mark.parametrize("name", ["SUPERCLAUDE_RUN_LEDGER", "SUPERCLAUDE_ASK_LEDGER"])
def test_worker_env_makes_a_relative_ledger_path_absolute(monkeypatch, tmp_path, name):
    monkeypatch.chdir(tmp_path)

    assert worker._worker_env({name: "l.json"})[name] == str(tmp_path / "l.json")


def test_worker_env_leaves_a_tilde_ledger_path_to_the_worker():
    env = {"SUPERCLAUDE_RUN_LEDGER": "~/l.json", "SUPERCLAUDE_ASK_LEDGER": "~a/l.json"}

    out = worker._worker_env(env)

    assert out["SUPERCLAUDE_RUN_LEDGER"] == "~/l.json"
    assert out["SUPERCLAUDE_ASK_LEDGER"] == "~a/l.json"


def test_worker_env_leaves_empty_and_absent_state_values_alone():
    out = worker._worker_env({"SUPERCLAUDE_ASK_LEDGER": "", "XDG_STATE_HOME": ""})

    assert out["SUPERCLAUDE_ASK_LEDGER"] == ""
    assert out["XDG_STATE_HOME"] == ""
    assert "SUPERCLAUDE_RUN_LEDGER" not in out


def test_worker_env_does_not_change_the_mapping_it_is_given(monkeypatch, tmp_path):
    monkeypatch.chdir(tmp_path)
    env = {"XDG_STATE_HOME": "s", "SUPERCLAUDE_RUN_LEDGER": "l.json"}

    worker._worker_env(env)

    assert env == {"XDG_STATE_HOME": "s", "SUPERCLAUDE_RUN_LEDGER": "l.json"}


def test_root_tick_drops_orca_identity(where, monkeypatch):
    # a hand tick inside an Orca terminal must scan what a cron tick (no identity) scans
    trusted_root_or_skip()
    given = {
        **ENV,
        "ORCA_AGENT_SESSION_ID": "sess-1347",
        "ORCA_TERMINAL_HANDLE": "term-1347",
    }
    started = []
    real_popen = subprocess.Popen

    def spy(argv, **kw):
        started.append(kw["env"])
        return real_popen(argv, **kw)

    monkeypatch.setattr(worker.subprocess, "Popen", spy)

    result = worker.run_tick(
        where.root,
        specs=[spec_for("ok")],
        refs=["fake_modules:S_ok"],
        state_home=where.home,
        env=given,
    )

    assert ran_ok(result)
    assert len(started) == 1
    assert "ORCA_AGENT_SESSION_ID" not in started[0]
    assert "ORCA_TERMINAL_HANDLE" not in started[0]
    # the caller's mapping is not changed
    assert given["ORCA_AGENT_SESSION_ID"] == "sess-1347"


def test_the_cwd_relative_names_are_the_state_home_and_the_two_ledger_variables():
    from superclaude.cli.asks import store
    from superclaude.cli.sweep import ledger

    assert worker._CWD_RELATIVE_VARS == (
        "XDG_STATE_HOME",
        ledger.LEDGER_ENV,
        store.LEDGER_ENV,
    )


@pytest.mark.parametrize(
    "case", ["explicit_relative", "relative_xdg", "default_home", "conflicting_env"]
)
def test_a_relative_state_home_names_one_folder_in_both_processes(
    where, tmp_path, monkeypatch, case
):
    trusted_root_or_skip()
    monkeypatch.chdir(tmp_path)
    env = {k: v for k, v in ENV.items() if k != "XDG_STATE_HOME"}
    state_home = None
    if case == "explicit_relative":
        state_home, base = "rel", tmp_path / "rel"
    elif case == "relative_xdg":
        monkeypatch.setenv("XDG_STATE_HOME", "rel")
        env["XDG_STATE_HOME"], base = "rel", tmp_path / "rel"
    elif case == "default_home":
        monkeypatch.setenv("HOME", str(tmp_path / "h"))
        monkeypatch.delenv("XDG_STATE_HOME", raising=False)
        env["HOME"], base = str(tmp_path / "h"), tmp_path / "h" / ".local" / "state"
    else:  # the caller's environment names another folder than the explicit state home
        state_home, base = where.home, where.home
        env["XDG_STATE_HOME"] = "conflict"

    result = worker.run_tick(
        where.root,
        specs=[spec_for("ok")],
        refs=["fake_modules:S_ok"],
        state_home=state_home,
        env=env,
    )

    folder = base / "superclaude" / "engine" / where.key
    record = state.read_module_state(folder / "fake" / "state.json")[0]
    assert ran_ok(result)
    assert list(tmp_path.glob("**/superclaude/engine/*")) == [folder]  # one lock tree
    assert record is not None
    assert result.modules[0]["status"] == record.status == "success"
    assert not (tmp_path / "conflict").exists()


# --- a module reads an earlier module's output in the same tick (issue 1347, Task 3) ----------------------


def handoff_tick(where, need="ok", **kw):
    return worker.run_tick(
        where.root,
        specs=[fake_modules.need_spec(need), fake_modules.dep_spec()],
        refs=[f"fake_modules:S_need_{need}", "fake_modules:S_dep"],
        state_home=where.home,
        env=ENV,
        **kw,
    )


def module_state_file(where, name: str) -> Path:
    return state.module_state_path(where.key, name, where.home)


def seen_by_dep(where) -> dict:
    return json.loads(
        (module_state_file(where, "dep").parent / "seen.json").read_text()
    )


def test_a_spec_and_a_context_built_the_old_way_still_work(tmp_path):
    spec = spec_for("ok")
    ctx = worker.ModuleContext(
        now=datetime.now(timezone.utc),
        deadline=time.monotonic() + 1,
        root=tmp_path,
        state_dir=tmp_path,
        params={},
    )

    assert spec.needs == ()
    assert dict(ctx.upstream) == {}


def test_a_module_with_needs_gets_the_output_of_its_need_in_the_same_worker_run(where):
    result = handoff_tick(where)

    assert result.status == "ran"
    assert seen_by_dep(where) == {"keys": ["need"], "marker": fake_modules.MARKER}
    assert (
        state.read_module_state(module_state_file(where, "dep"))[0].status == "success"
    )


def test_a_degraded_need_still_hands_its_output_on(where):
    handoff_tick(where, need="degraded")

    assert seen_by_dep(where)["marker"] == fake_modules.MARKER
    assert (
        state.read_module_state(module_state_file(where, "need"))[0].status
        == "degraded"
    )


def test_a_payload_is_never_written_to_a_state_json(where):
    handoff_tick(where)

    files = list(where.home.rglob("state.json"))
    assert len(files) == 2
    assert all(fake_modules.MARKER not in f.read_text() for f in files)


def test_a_need_that_failed_leaves_the_dependent_s_record_byte_identical(where):
    put_dep = old_success(module_id="dep")
    state.write_module_state(module_state_file(where, "dep"), put_dep)
    before = module_state_file(where, "dep").read_bytes()

    result = handoff_tick(where, need="fail")

    assert result.status == "ran"
    assert (
        state.read_module_state(module_state_file(where, "need"))[0].status == "failed"
    )
    assert module_state_file(where, "dep").read_bytes() == before
    assert not (module_state_file(where, "dep").parent / "seen.json").exists()


def test_a_skipped_dependent_does_not_stop_the_modules_after_it(where):
    """The dependent is skipped, not crashed: the worker exits 0 and a later module still runs."""
    result = worker.run_tick(
        where.root,
        specs=[
            fake_modules.need_spec("fail"),
            fake_modules.dep_spec(),
            fake_modules.spec_for("ok"),
        ],
        refs=[
            "fake_modules:S_need_fail",
            "fake_modules:S_dep",
            "fake_modules:S_ok",
        ],
        state_home=where.home,
        env=ENV,
    )

    assert result.status == "ran" and result.worker_exit == 0
    assert not module_state_file(where, "dep").exists()  # skipped: never given a record
    assert (
        state.read_module_state(module_state_file(where, "fake"))[0].status == "success"
    )


def test_a_dependent_is_not_run_when_its_need_is_not_due(where):
    fresh = iso_utc(datetime.now(timezone.utc))
    state.write_module_state(
        module_state_file(where, "need"),
        old_success(module_id="need", cycle_started_at=fresh, started_at=fresh),
    )

    result = handoff_tick(where)

    assert result.status == "nothing_due"
    assert not module_state_file(
        where, "dep"
    ).exists()  # an absent record is due by its own rule


def test_a_dependent_is_due_exactly_when_its_need_is(where):
    specs = [fake_modules.need_spec("ok"), fake_modules.dep_spec()]
    now = datetime.now(timezone.utc)

    both = worker.plan_tick(specs, where.key, where.home, now)
    assert [(s.name, retry) for s, retry in both] == [("need", False), ("dep", False)]

    fresh = iso_utc(now)
    state.write_module_state(
        module_state_file(where, "need"),
        old_success(module_id="need", cycle_started_at=fresh, started_at=fresh),
    )
    state.write_module_state(  # the dependent's own record would be due by cadence and by retry
        module_state_file(where, "dep"),
        old_success(module_id="dep", status="failed", reason_code="x"),
    )
    assert worker.plan_tick(specs, where.key, where.home, now) == []


def test_module_flag_on_the_need_runs_only_the_need(where):
    specs = [fake_modules.need_spec("ok"), fake_modules.dep_spec()]
    now = datetime.now(timezone.utc)

    names = [
        s.name
        for s, _ in worker.plan_tick(specs, where.key, where.home, now, only="need")
    ]
    result = handoff_tick(where, only="need")

    assert names == ["need"]
    assert result.status == "ran"
    assert module_state_file(where, "need").exists()
    assert not module_state_file(where, "dep").exists()


def test_module_flag_on_the_dependent_runs_both(where):
    specs = [fake_modules.need_spec("ok"), fake_modules.dep_spec()]
    now = datetime.now(timezone.utc)

    names = [
        s.name
        for s, _ in worker.plan_tick(specs, where.key, where.home, now, only="dep")
    ]
    result = handoff_tick(where, only="dep")

    assert names == ["need", "dep"]
    assert result.status == "ran"
    assert seen_by_dep(where)["marker"] == fake_modules.MARKER


class _Stuck:
    pid = 4_000_000

    def wait(self, timeout=None):
        assert timeout is not None  # an unbounded wait would hang the tick
        raise subprocess.TimeoutExpired("worker", timeout)


def test_a_worker_that_cannot_be_signalled_and_never_exits_gives_false(monkeypatch):
    def refuse(pgid, sig):
        raise PermissionError

    monkeypatch.setattr(worker.os, "killpg", refuse)
    assert worker.end_group(_Stuck(), 0.01, 0.01) is False


def test_a_surviving_group_member_gives_false(monkeypatch):
    class Exited:
        pid = 4_000_000

        def wait(self, timeout=None):
            return 0

    monkeypatch.setattr(worker.os, "killpg", lambda pgid, sig: None)
    assert worker.end_group(Exited(), 0.01, 0.01) is False
