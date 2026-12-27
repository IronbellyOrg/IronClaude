"""``engine tick`` and ``engine status`` (issue 1210, Task 14 of the Stage 1 plan).

Every test keeps the engine state under ``tmp_path`` (``XDG_STATE_HOME``) and the Run ledger under
``tmp_path`` (``SUPERCLAUDE_RUN_LEDGER``). The tick tests swap the registry for a fake module; the
child process finds it through ``PYTHONPATH``.
"""

from __future__ import annotations

import dataclasses
import json
import os
import re
import subprocess
import time
from datetime import datetime, timedelta, timezone
from pathlib import Path
from types import SimpleNamespace

import pytest
from click.testing import CliRunner

from superclaude.cli.asks import commands as asks_commands
from superclaude.cli.asks import relay
from superclaude.cli.engine import cli as engine_cli
from superclaude.cli.engine import registry, schedule, state, worker
from superclaude.cli.engine.clock import iso_utc, parse_time, utc_now
from superclaude.cli.main import main

from . import fake_modules
from .test_worker import trusted_root_or_skip

HERE = Path(__file__).resolve().parent
LEDGER_BYTES = b'{"last_scan_at": "2026-01-01T00:00:00Z"}\n'


@pytest.fixture
def where(tmp_path, monkeypatch):
    root = tmp_path / "checkout"
    root.mkdir()
    xdg = tmp_path / "xdg"
    xdg.mkdir()
    ledger = tmp_path / "run-ledger.json"
    ledger.write_bytes(LEDGER_BYTES)
    monkeypatch.setenv("XDG_STATE_HOME", str(xdg))
    monkeypatch.setenv("SUPERCLAUDE_RUN_LEDGER", str(ledger))
    monkeypatch.setenv(
        "PYTHONPATH", os.pathsep.join([str(HERE), os.environ.get("PYTHONPATH", "")])
    )
    monkeypatch.syspath_prepend(str(HERE))
    return SimpleNamespace(root=root.resolve(), xdg=xdg, ledger=ledger)


@pytest.fixture
def fake(monkeypatch):
    """Put one fake tick module in the registry; ``use("where")`` picks its behavior."""

    def use(behavior: str) -> None:
        monkeypatch.setattr(registry, "MODULES", (f"fake_modules:S_{behavior}",))

    use("ok")
    return use


def run(*args: str):
    return CliRunner().invoke(main, ["engine", *args])


def tick(where, *extra: str):
    return run("tick", "--root", str(where.root), *extra)


def tree(path: Path):
    return sorted(
        (str(p), p.stat().st_mtime_ns, p.stat().st_size) for p in path.rglob("*")
    )


# --- tick ----------------------------------------------------------------------------------------


def test_a_tick_prints_exactly_one_json_object(where, fake):
    result = tick(where)

    assert result.exit_code == 0, result.stderr
    body = json.loads(result.stdout)  # the whole of stdout is one object
    assert result.stdout.count("\n") == 1
    assert body["schema_version"] == 1
    assert (body["status"], body["root"]) == ("ran", str(where.root))
    [row] = body["modules"]
    assert (row["name"], row["status"], row["reason_code"]) == ("fake", "success", None)
    assert isinstance(row["duration_s"], float)


def test_a_failing_module_still_exits_0_and_shows_in_its_record(where, fake):
    fake("not_ok")

    result = tick(where)

    assert result.exit_code == 0
    [row] = json.loads(result.stdout)["modules"]
    assert (row["status"], row["reason_code"]) == ("failed", "bad_input")


def test_a_tick_with_nothing_due_is_fast_and_starts_no_worker(where, fake, monkeypatch):
    assert json.loads(tick(where).stdout)["status"] == "ran"

    def no_worker(*args, **kw):
        raise AssertionError("a worker was started")

    monkeypatch.setattr(subprocess, "Popen", no_worker)
    began = time.monotonic()
    result = tick(where)
    elapsed = time.monotonic() - began

    assert result.exit_code == 0, result.stderr
    assert json.loads(result.stdout)["status"] == "nothing_due"
    assert json.loads(result.stdout)["modules"] == []
    assert elapsed < 1.0


def test_a_tick_started_from_tmp_scans_the_given_root(where, fake, monkeypatch):
    fake("where")
    monkeypatch.chdir("/tmp")

    result = tick(where)

    assert result.exit_code == 0, result.stderr
    folder = state.module_state_path(
        state.root_key(where.root), "fake", where.xdg
    ).parent
    seen = json.loads((folder / "where.json").read_text())
    assert seen == {"root": str(where.root), "cwd": "/"}


def test_a_held_lock_gives_skipped_overlap_and_reads_nothing(where, fake):
    key = state.root_key(where.root)
    with schedule.tick_lock(key, where.xdg):
        result = tick(where)

    assert result.exit_code == 0
    assert json.loads(result.stdout)["status"] == "skipped_overlap"
    assert not state.module_state_path(key, "fake", where.xdg).exists()


def test_a_flock_error_that_is_not_contention_exits_1(where, fake, monkeypatch):
    import errno
    import fcntl

    def refuse(fd, operation):
        raise OSError(errno.ENOLCK, "No locks available")

    monkeypatch.setattr(fcntl, "flock", refuse)

    result = tick(where)

    assert result.exit_code == 1
    assert result.stdout == ""
    assert result.stderr == "[engine tick] OSError\n"


def test_a_tick_leaves_the_run_ledger_bytes_unchanged(where, fake):
    assert json.loads(tick(where).stdout)["status"] == "ran"

    assert (
        where.ledger.read_bytes() == LEDGER_BYTES
    )  # last_scan_at is written by asks relay


@pytest.mark.parametrize("name", ["nope"])  # issue 1399: ``asks`` is a tick module now
def test_an_unregistered_or_non_tick_module_exits_2_and_changes_nothing(where, name):
    result = tick(where, "--module", name)

    assert result.exit_code == 2
    assert name in result.stderr
    assert where.ledger.read_bytes() == LEDGER_BYTES
    assert not (where.xdg / "superclaude" / "engine").exists()  # no folder, so no lock


def test_the_real_module_set_passes_validate_and_keeps_its_order():
    specs = registry.modules()

    registry.validate(
        specs
    )  # raises nothing: 100 + 45 + 60 + 65 + 30 is within the tick budget
    assert [s.name for s in specs] == ["sweep", "asks", "coord_watch", "unstick"]


def test_tick_module_asks_is_no_longer_a_usage_error_and_runs_the_sweep_it_needs(
    where, monkeypatch
):
    """Issue 1399: ``asks`` is an engine-tick module. ``worker.run_tick`` is stubbed, so no worker,
    sweep or Orca call starts; the need closure shows that the sweep runs before the relay."""
    seen: dict = {}

    def stub(root, *, specs, refs, only=None, **kw):
        seen["only"] = only
        seen["wanted"] = worker._with_needs(list(specs), only)
        return worker.TickResult("nothing_due")

    monkeypatch.setattr(worker, "run_tick", stub)

    result = tick(where, "--module", "asks")

    assert result.exit_code == 0, result.stderr
    assert json.loads(result.stdout)["status"] == "nothing_due"
    assert seen["only"] == "asks"
    assert seen["wanted"] == {
        "sweep",
        "asks",
    }  # the need runs with it; the watcher does not


def test_module_restricts_a_tick_to_that_module(where, fake):
    result = tick(where, "--module", "fake")

    assert json.loads(result.stdout)["status"] == "ran"


def test_a_missing_root_is_a_usage_error(where, fake):
    result = run("tick", "--root", str(where.root / "absent"))

    assert result.exit_code == 2


def test_a_controller_failure_exits_1_with_the_error_kind_only(
    where, fake, monkeypatch
):
    def boom(*args, **kw):
        raise OSError("secret path /x/y")

    monkeypatch.setattr(worker, "run_tick", boom)

    result = tick(where)

    assert result.exit_code == 1
    assert result.stdout == ""
    assert result.stderr == "[engine tick] OSError\n"


def test_engine_tick_with_root_slash_exits_1(where, fake):
    result = run("tick", "--root", "/")

    assert result.exit_code == 1
    assert result.stdout == ""
    assert result.stderr == "[engine tick] UntrustedCwd: root_holds_cwd\n"
    assert not (where.xdg / "superclaude").exists()  # no engine folder, no lock file


# --- tick --workspace (issue 1561) ------------------------------------------------------------------
# Every test sets ``ORCA_CLI_COMMAND`` to a missing file and ``HOME`` to a folder under ``tmp_path``: the
# Orca source of discovery then reports ``missing``, no real Orca is called and the real
# ``~/.aidev/engine-exclude`` is never read (the ``where`` fixture sets neither).

SHA = "0123456789abcdef0123456789abcdef01234567"


@pytest.fixture
def wspace(where, tmp_path, monkeypatch):
    monkeypatch.setenv("ORCA_CLI_COMMAND", str(tmp_path / "no-orca"))
    monkeypatch.setenv("HOME", str(tmp_path / "home"))
    # a cron job starts in a folder that is no checkout; started inside this repository, the
    # ``PYTHONPATH`` entry of ``where`` (under it) would be dropped as untrusted
    monkeypatch.chdir(tmp_path)
    folder = tmp_path / "workspaces"
    folder.mkdir()
    return folder


def clone(parent: Path, name: str, head: str = SHA + "\n") -> Path:
    folder = parent / name
    (folder / ".git").mkdir(parents=True)
    (folder / ".git" / "HEAD").write_text(head, encoding="utf-8")
    return folder.resolve()


def wtick(folder: Path, *extra: str):
    return run("tick", "--workspace", str(folder), *extra)


@pytest.mark.parametrize("args", [[], ["--root", "R", "--workspace", "W"]])
def test_exactly_one_of_root_and_workspace_is_required(where, wspace, args):
    args = [
        str(where.root) if a == "R" else str(wspace) if a == "W" else a for a in args
    ]

    result = run("tick", *args)

    assert result.exit_code == 2
    assert "--root" in result.stderr and "--workspace" in result.stderr
    assert not (where.xdg / "superclaude").exists()


def test_a_workspace_with_no_project_prints_no_project_and_touches_nothing(
    where, fake, wspace
):
    result = wtick(wspace)

    assert result.exit_code == 0, result.stderr
    assert result.stderr == ""
    assert json.loads(result.stdout) == {
        "schema_version": 1,
        "status": "no_project",
        "workspace": str(wspace),
        "candidates": 0,
    }
    assert not (where.xdg / "superclaude").exists()  # A1: no state folder, no lock


def test_a_missing_or_symlinked_workspace_prints_no_workspace_and_exits_0(
    where, fake, wspace, tmp_path
):
    link = tmp_path / "link"
    link.symlink_to(clone(tmp_path / "elsewhere", "a").parent, target_is_directory=True)

    for path in (tmp_path / "absent", link):
        result = wtick(path)
        assert result.exit_code == 0, result.stderr
        body = json.loads(result.stdout)
        assert (body["status"], body["candidates"]) == ("no_workspace", 0)
    assert not (where.xdg / "superclaude").exists()


def test_an_unreadable_exclude_file_starts_no_scan_and_exits_1(
    where, fake, wspace, tmp_path
):
    clone(wspace, "a")
    (tmp_path / "home" / ".aidev" / "engine-exclude").mkdir(
        parents=True
    )  # a folder, not a file

    result = wtick(wspace)

    assert result.exit_code == 1
    assert json.loads(result.stdout)["status"] == "exclude_unreadable"
    assert result.stderr == "[engine tick] ExcludeUnreadable\n"
    assert not (where.xdg / "superclaude").exists()


def test_two_ready_clones_both_run_through_the_real_worker(where, fake, wspace):
    a, b = clone(wspace, "a"), clone(wspace, "b")

    result = wtick(wspace)

    assert result.exit_code == 0, result.stderr
    body = json.loads(result.stdout)
    assert (body["status"], body["candidates"], body["deferred"]) == ("ran", 2, [])
    assert [(p["root"], p["status"]) for p in body["projects"]] == [
        (str(a), "ran"),
        (str(b), "ran"),
    ]
    for project in body["projects"]:
        assert [m["status"] for m in project["modules"]] == ["success"]
    keys = {state.root_key(a), state.root_key(b)}
    assert len(keys) == 2
    for key in keys:
        assert state.module_state_path(key, "fake", where.xdg).is_file()


def test_a_tick_that_defers_every_project_prints_deferred_not_ran(
    where, fake, wspace, monkeypatch
):
    from superclaude.cli.engine import workspace as wsmod

    a = clone(wspace, "a")
    monkeypatch.setattr(
        wsmod, "TICK_BUDGET_S", 40.0
    )  # 10 s usable: under the 20 s minimum
    monkeypatch.setattr(
        worker, "run_tick", lambda *a, **k: pytest.fail("no project may be ticked")
    )

    result = wtick(wspace)

    assert result.exit_code == 0, result.stderr
    body = json.loads(result.stdout)
    assert (body["status"], body["candidates"]) == ("deferred", 1)
    assert (body["projects"], body["deferred"]) == ([], [str(a)])


def test_a_controller_failure_of_one_project_prints_the_json_then_exits_1(
    where, fake, wspace, monkeypatch
):
    clone(wspace, "a"), clone(wspace, "b")

    def tick_one(root, **kw):
        if Path(root).name == "a":
            raise OSError("secret path /x/y")
        return worker.TickResult("nothing_due")

    monkeypatch.setattr(worker, "run_tick", tick_one)

    result = wtick(wspace)

    assert result.exit_code == 1
    body = json.loads(result.stdout)
    assert [(Path(p["root"]).name, p["status"]) for p in body["projects"]] == [
        ("a", "controller_failed"),
        ("b", "nothing_due"),
    ]
    assert body["projects"][0]["error"] == "OSError"
    # the controller's quiet log line comes first; the failure line names the class only
    assert result.stderr.splitlines()[-1] == "[engine tick] OSError"
    assert "secret" not in result.stderr


def test_a_candidate_is_scanned_only_once_its_head_resolves(where, fake, wspace):
    folder = clone(
        wspace, "a", head="ref: refs/heads/main\n"
    )  # the ref is not there yet (A3)

    first = wtick(wspace)

    assert json.loads(first.stdout)["status"] == "no_project"
    assert not (where.xdg / "superclaude").exists()  # no state folder, no lock
    ref = folder / ".git" / "refs" / "heads" / "main"
    ref.parent.mkdir(parents=True)
    ref.write_text(SHA + "\n", encoding="utf-8")

    second = json.loads(wtick(wspace).stdout)

    assert [(p["root"], p["status"]) for p in second["projects"]] == [
        (str(folder), "ran")
    ]
    assert state.module_state_path(state.root_key(folder), "fake", where.xdg).is_file()


def test_an_unregistered_module_with_a_workspace_exits_2(where, wspace):
    result = wtick(wspace, "--module", "nope")

    assert result.exit_code == 2
    assert "nope" in result.stderr
    assert not (where.xdg / "superclaude").exists()


def test_tick_help_lists_workspace():
    result = run("tick", "--help")

    assert result.exit_code == 0
    assert "--workspace" in result.stdout and "--root" in result.stdout


# --- status --------------------------------------------------------------------------------------


def status_json(where):
    result = run("status", "--root", str(where.root), "--json")
    assert result.exit_code == 0, result.stderr
    return json.loads(result.stdout)


def test_status_lists_exactly_the_four_modules(where):
    body = status_json(where)

    sweep, asks, watch, unstick = body["modules"]
    assert unstick["name"] == "unstick"
    assert (watch["name"], watch["trigger"], watch["cadence_s"]) == (
        "coord_watch",
        "engine-tick",
        300,
    )
    assert watch["state"] is None and watch["health"]["healthy"] is False
    assert (sweep["name"], sweep["trigger"], sweep["cadence_s"]) == (
        "sweep",
        "engine-tick",
        300,
    )
    assert (asks["name"], asks["trigger"], asks["cadence_s"]) == (
        "asks",
        "engine-tick",
        300,
    )
    # issue 1399: the ask relay is a tick module, so it has a state record and health like the others
    assert asks["state"] is None and asks["health"]["healthy"] is False
    assert len(body["modules"]) == 4


def test_status_writes_nothing_and_takes_no_lock(where, monkeypatch):
    def no_lock(*args, **kw):
        raise AssertionError("status took the tick lock")

    monkeypatch.setattr(schedule, "tick_lock", no_lock)
    before = (tree(where.xdg), tree(where.root), where.ledger.read_bytes())

    status_json(where)
    assert run("status", "--root", str(where.root)).exit_code == 0

    assert (tree(where.xdg), tree(where.root), where.ledger.read_bytes()) == before


def sweep_record(where, scan_age_s: float | None):
    now = utc_now()
    stamp = None if scan_age_s is None else iso_utc(now - timedelta(seconds=scan_age_s))
    record = state.ModuleState(
        module_id="sweep",
        root_key=state.root_key(where.root),
        attempt_id="a",
        started_at=iso_utc(now - timedelta(seconds=5)),
        cycle_started_at=iso_utc(now - timedelta(seconds=5)),
        status="success",
        finished_at=iso_utc(now),
        last_success_at=stamp,
        last_complete_scan_at=stamp,
    )
    path = state.module_state_path(state.root_key(where.root), "sweep", where.xdg)
    state.write_module_state(path, record)
    return path


@pytest.mark.parametrize(
    # 570, not 599: the record ages while the command starts on a busy runner
    ("age", "healthy"),
    [(30, True), (570, True), (601, False), (None, False)],
)
def test_the_sweep_is_healthy_only_with_a_recent_complete_scan(where, age, healthy):
    sweep_record(where, age)

    health = status_json(where)["modules"][0]["health"]

    assert health["healthy"] is healthy
    assert (health["problem"] == "") is healthy


def test_a_missing_state_is_unhealthy_with_its_problem_text(where):
    row = status_json(where)["modules"][0]

    assert row["state"] is None
    assert row["health"] == {"healthy": False, "problem": "no state file"}


def test_an_unusable_state_is_unhealthy_and_left_as_it_was(where):
    path = sweep_record(where, 30)
    path.write_text("[1, 2]")

    row = status_json(where)["modules"][0]

    assert row["health"] == {
        "healthy": False,
        "problem": "state file is not a JSON object",
    }
    assert path.read_text() == "[1, 2]"  # status never repairs


def test_the_text_form_names_each_module(where):
    out = run("status", "--root", str(where.root)).stdout

    assert "sweep: trigger=engine-tick cadence_s=300 UNHEALTHY" in out
    assert "asks: trigger=engine-tick cadence_s=300 UNHEALTHY" in out
    assert "coord_watch: trigger=engine-tick cadence_s=300 UNHEALTHY" in out


# --- liveness: last attempt, age and running-since (issue 1347, Task 8) ---------------------------


def liveness_record(where, **fields):
    began = fields.pop("started_at", iso_utc(utc_now() - timedelta(seconds=5)))
    record = state.ModuleState(
        module_id="sweep",
        root_key=state.root_key(where.root),
        attempt_id="a",
        started_at=began,
        cycle_started_at=began,
        **fields,
    )
    path = state.module_state_path(state.root_key(where.root), "sweep", where.xdg)
    state.write_module_state(path, record)


def sweep_line(where):
    out = run("status", "--root", str(where.root)).stdout
    [line] = [ln for ln in out.splitlines() if ln.startswith("sweep:")]
    return line


def test_a_recent_degraded_attempt_shows_its_finish_and_age(where):
    finished = iso_utc(utc_now() - timedelta(seconds=90))
    liveness_record(
        where, status="degraded", finished_at=finished, reason_code="send_refused"
    )

    row = status_json(where)["modules"][0]
    line = sweep_line(where)

    assert 90 <= row["age_s"] < 150
    assert f"last_attempt_finished_at={finished} age=" in line
    assert "status=degraded reason_code=send_refused" in line
    assert "running_since" not in line


def test_a_killed_attempt_left_running_shows_running_since_and_a_large_age(where):
    began = iso_utc(utc_now() - timedelta(seconds=7200))
    liveness_record(where, status="running", started_at=began)

    row = status_json(where)["modules"][0]
    line = sweep_line(where)

    assert row["state"]["status"] == "running"
    assert row["age_s"] >= 7200
    assert row["health"]["healthy"] is False  # healthy keeps its 600 s rule
    assert f"running_since={began}" in line
    assert "last_attempt_finished_at=None" in line
    assert int(re.search(r"age=(\d+)s", line).group(1)) >= 7200


def test_a_module_with_no_record_shows_no_age_and_no_running_since(where):
    row = status_json(where)["modules"][0]
    line = sweep_line(where)

    assert row["state"] is None and row["age_s"] is None
    assert "age=" not in line and "running_since" not in line
    assert "last_attempt_finished_at" not in line


# --- status --workspace: one block per project (issue 1347, Task 9) -------------------------------------
# Uses the ``wspace`` fixture of the tick tests: ``ORCA_CLI_COMMAND`` is a missing file, ``HOME`` is under
# ``tmp_path`` and the working folder is no checkout, so discovery never reaches a real Orca.

NOW = datetime(2026, 12, 21, 12, 0, tzinfo=timezone.utc)


def put_record(where, root: Path, **fields):
    began = fields.pop("started_at", iso_utc(utc_now() - timedelta(seconds=5)))
    key = state.root_key(root)
    record = state.ModuleState(
        module_id="sweep",
        root_key=key,
        attempt_id="a",
        started_at=began,
        cycle_started_at=began,
        **fields,
    )
    state.write_module_state(state.module_state_path(key, "sweep", where.xdg), record)
    return record


def wstatus(folder: Path, *extra: str):
    return run("status", "--workspace", str(folder), *extra)


def test_status_workspace_with_one_project_prints_one_block(where, wspace):
    a = clone(wspace, "a")
    finished = iso_utc(utc_now() - timedelta(seconds=90))
    put_record(where, a, status="degraded", finished_at=finished, reason_code="x")

    body = json.loads(wstatus(wspace, "--json").stdout)
    text = wstatus(wspace).stdout

    [project] = body["projects"]
    assert project["root"] == str(a)
    assert [m["name"] for m in project["modules"]] == [
        "sweep",
        "asks",
        "coord_watch",
        "unstick",
    ]
    assert 90 <= project["modules"][0]["age_s"] < 150
    assert project["modules"][1]["age_s"] is None
    lines = text.splitlines()
    assert lines[0] == f"project: {a}"
    assert f"last_attempt_finished_at={finished} age=" in lines[1]
    assert len(lines) == 5


def test_status_workspace_with_many_projects_prints_a_block_each(where, wspace):
    a, b = clone(wspace, "a"), clone(wspace, "b")
    put_record(where, a, status="success", finished_at=iso_utc(utc_now()))

    body = json.loads(wstatus(wspace, "--json").stdout)
    text = wstatus(wspace).stdout

    assert [p["root"] for p in body["projects"]] == [str(a), str(b)]
    assert body["projects"][0]["modules"][0]["state"]["status"] == "success"
    assert body["projects"][1]["modules"][0]["state"] is None  # no record: no age
    assert [ln for ln in text.splitlines() if ln.startswith("project: ")] == [
        f"project: {a}",
        f"project: {b}",
    ]


def test_status_workspace_writes_nothing(where, wspace):
    clone(wspace, "a")
    before = (tree(where.xdg), tree(wspace))

    assert wstatus(wspace).exit_code == 0
    assert wstatus(wspace, "--json").exit_code == 0

    assert (tree(where.xdg), tree(wspace)) == before


def test_status_workspace_with_no_project_is_a_fault_and_exits_nonzero(where, wspace):
    result = wstatus(wspace)

    assert result.exit_code == 1
    assert "no_project" in result.stderr
    assert result.stdout == ""  # never an empty table
    assert wstatus(wspace, "--json").stdout == ""


def test_status_workspace_on_a_missing_folder_is_a_fault(where, wspace):
    result = wstatus(wspace / "absent")

    assert result.exit_code == 1
    assert "NoWorkspace" in result.stderr and result.stdout == ""


def test_status_takes_root_or_workspace_not_both(where, wspace):
    result = run("status", "--root", str(where.root), "--workspace", str(wspace))

    assert result.exit_code == 2
    assert "--root" in result.stderr and "--workspace" in result.stderr


@pytest.mark.parametrize("planted_in", ["checkout", "workspace", "elsewhere"])
def test_status_workspace_never_runs_a_planted_orca(
    where, wspace, tmp_path, monkeypatch, planted_in
):
    """Discovery runs only through ``_isolated_orca``: an ``orca`` in the working folder or the workspace is never run."""
    trusted_root_or_skip()
    a = clone(wspace, "a")
    folder = {
        "checkout": a,
        "workspace": wspace,
        "elsewhere": clone(tmp_path, "elsewhere"),
    }[planted_in]
    marker = tmp_path / "ran-the-planted-orca"
    planted = folder / "orca"
    planted.write_text(
        f"#!/bin/sh\n/bin/touch {marker}\necho '{{}}'\n", encoding="utf-8"
    )
    planted.chmod(0o755)
    trusted = tmp_path / "trusted-bin"
    trusted.mkdir()
    monkeypatch.delenv(
        "ORCA_CLI_COMMAND"
    )  # the default lookup: orca-ide, then orca, on PATH
    monkeypatch.setenv("PATH", os.pathsep.join([".", str(folder), str(trusted)]))
    monkeypatch.chdir(folder)

    result = wstatus(wspace, "--json")

    assert not marker.exists()
    assert result.exit_code == 0, result.stderr
    assert [p["root"] for p in json.loads(result.stdout)["projects"]] == [str(a)]


def test_status_root_output_is_byte_identical_to_the_task_8_output(where, monkeypatch):
    monkeypatch.setattr(engine_cli, "utc_now", lambda: NOW)
    began, done = (iso_utc(NOW - timedelta(seconds=s)) for s in (61, 30))
    scan = iso_utc(NOW - timedelta(seconds=300))
    record = put_record(
        where,
        where.root,
        status="degraded",
        started_at=began,
        finished_at=done,
        reason_code="send_refused",
        last_complete_scan_at=scan,
    )

    text = run("status", "--root", str(where.root))
    as_json = run("status", "--root", str(where.root), "--json")

    assert text.stdout == (
        "sweep: trigger=engine-tick cadence_s=300 healthy status=degraded "
        f"reason_code=send_refused last_attempt_finished_at={done} age=30s\n"
        "asks: trigger=engine-tick cadence_s=300 UNHEALTHY (no state file)\n"
        "coord_watch: trigger=engine-tick cadence_s=300 UNHEALTHY (no state file)\n"
        "unstick: trigger=engine-tick cadence_s=300 UNHEALTHY (no state file)\n"
    )
    body = json.loads(as_json.stdout)
    assert list(body) == ["checked_at", "modules", "root", "schema_version"]
    assert (body["checked_at"], body["root"]) == (iso_utc(NOW), str(where.root))
    assert as_json.stdout.endswith("\n") and as_json.stdout.count("\n") == 1
    sweep, asks, watch, unstick = body["modules"]
    assert unstick["name"] == "unstick"
    assert sweep == {
        "name": "sweep",
        "trigger": "engine-tick",
        "cadence_s": 300,
        "state": dataclasses.asdict(record),
        "state_problem": "",
        "health": {"healthy": True, "problem": ""},
        "age_s": 30,
    }
    for row in (asks, watch):
        assert row["state"] is None and row["age_s"] is None
        assert row["health"] == {"healthy": False, "problem": "no state file"}


# --- one warning line after an hour degraded (issue 1735) ----------------------------------------------


def warned(where, monkeypatch, age_s: int, **fields):
    """``(since, WARNING lines of the text, the sweep row's warning)`` for a stretch ``age_s`` old."""
    monkeypatch.setattr(engine_cli, "utc_now", lambda: NOW)
    since = iso_utc(NOW - timedelta(seconds=age_s))
    put_record(where, where.root, degraded_since=since, **fields)
    text = run("status", "--root", str(where.root)).stdout
    lines = [ln for ln in text.splitlines() if ln.startswith("WARNING:")]
    return since, lines, status_json(where)["modules"][0].get("warning")


@pytest.mark.parametrize("status", ["degraded", "failed"])
def test_status_warns_once_when_degraded_for_an_hour(where, monkeypatch, status):
    since, lines, warning = warned(
        where, monkeypatch, 3600, status=status, reason_code="run_mismatch"
    )

    assert lines == [
        f"WARNING: sweep degraded: no successful run since {since} (60 min), "
        "reason_code=run_mismatch"
    ]
    assert warning == lines[0]


def test_status_does_not_warn_before_an_hour(where, monkeypatch):
    _, lines, warning = warned(
        where, monkeypatch, 3599, status="degraded", reason_code="x"
    )

    assert (lines, warning) == ([], None)


def test_the_warning_says_none_recorded_when_there_is_no_reason(where, monkeypatch):
    _, [line], _ = warned(where, monkeypatch, 7259, status="running")

    assert "no successful run since" in line and "(120 min)" in line
    assert line.endswith("reason_code=none recorded")


# --- the change watcher in a real tick (issue 1347, Task 10) -------------------------------------------
# The sweep is a stand-in that hands on a complete scan whose rows a test sets; ``coord_watch`` is the
# real module and its send goes to a fake Orca executable that refuses. The module finds the coordinator
# Run itself, so the fake Orca answers ``run-list`` with that Run, and a ``git`` stand-in first on
# ``PATH`` answers the origin read with a GitHub URL (issue 1347, follow-up).

FAKE_ORCA = """#!/bin/sh
printf '%s\\n' "$@" >> "$FAKE_ORCA_LOG"
if [ "$2" = "run-list" ]; then
  echo '{"ok":true,"result":{"runs":[{"id":"run_0123456789ab","objective":"COORD-IronClaude: relay"}]}}'
  exit 0
fi
echo '{"ok":false,"error":{"message":"no such run"}}'
exit 1
"""
FAKE_GIT = """#!/bin/sh
echo "https://github.com/IronbellyOrg/IronClaude.git"
"""
BASE = [["orca:d1", "working", None]]
ASKING = [*BASE, ["orca:d2", "waiting on a person", "a"]]


@pytest.fixture
def watcher(where, tmp_path, monkeypatch):
    monkeypatch.setattr(
        registry,
        "MODULES",
        ("fake_modules:S_sweepstub", "superclaude.cli.coord_watch.module:SPEC"),
    )
    rows = tmp_path / "rows.json"
    exe = tmp_path / "fake-orca"
    exe.write_text(FAKE_ORCA)
    exe.chmod(0o755)
    log = tmp_path / "orca-calls.log"
    bin_dir = tmp_path / "bin"
    bin_dir.mkdir()
    (bin_dir / "git").write_text(FAKE_GIT)
    (bin_dir / "git").chmod(0o755)
    monkeypatch.setenv("PATH", f"{bin_dir}{os.pathsep}{os.environ['PATH']}")
    monkeypatch.setenv(fake_modules.ROWS_ENV, str(rows))
    monkeypatch.setenv("ORCA_CLI_COMMAND", str(exe))
    monkeypatch.setenv("FAKE_ORCA_LOG", str(log))

    def see(value):
        rows.write_text(json.dumps(value))

    def again():
        """Make both modules due again: their cycle started 400 s earlier."""
        key = state.root_key(where.root)
        for name in ("sweep", "coord_watch"):
            path = state.module_state_path(key, name, where.xdg)
            record, _ = state.read_module_state(path)
            earlier = parse_time(record.cycle_started_at) - timedelta(seconds=400)
            state.write_module_state(
                path, dataclasses.replace(record, cycle_started_at=iso_utc(earlier))
            )

    return SimpleNamespace(see=see, again=again, log=log)


@pytest.fixture
def refused(where, watcher):
    """Three ticks: a seed, a first refused send (still ``success``), a second one (``degraded``)."""
    watcher.see(BASE)
    assert tick(where).exit_code == 0
    watcher.see(ASKING)
    watcher.again()
    assert tick(where).exit_code == 0
    watcher.again()
    assert tick(where).exit_code == 0
    return watcher


def test_the_watcher_runs_after_the_sweep_and_status_shows_its_record_and_health(
    where, watcher
):
    watcher.see(BASE)

    body = json.loads(tick(where).stdout)

    assert [(r["name"], r["status"]) for r in body["modules"]] == [
        ("sweep", "success"),
        ("coord_watch", "success"),
    ]
    sweep, watch = (m for m in status_json(where)["modules"] if m["state"])
    assert watch["name"] == "coord_watch" and watch["state"]["status"] == "success"
    assert watch["health"] == {"healthy": True, "problem": ""}
    # a quiet seed sends nothing: the log holds the one ``run-list`` read and no ``send``
    assert "send" not in watcher.log.read_text()
    assert watcher.log.read_text().split() == [
        "orchestration",
        "run-list",
        "--json",
        "--limit",
        "100",
    ]


def test_a_refused_send_leaves_send_refused_in_the_watcher_record(where, refused):
    watch = [m for m in status_json(where)["modules"] if m["name"] == "coord_watch"][0]

    assert (watch["state"]["status"], watch["state"]["reason_code"]) == (
        "degraded",
        "send_refused",
    )
    calls = refused.log.read_text().count("--payload")
    assert calls == 2  # one send on each of the two ticks, nothing in the seed tick


def test_the_text_status_shows_degraded_and_send_refused_on_the_watcher_line(
    where, refused
):
    out = run("status", "--root", str(where.root)).stdout

    [line] = [ln for ln in out.splitlines() if ln.startswith("coord_watch:")]
    assert "status=degraded" in line and "reason_code=send_refused" in line
    [sweep] = [ln for ln in out.splitlines() if ln.startswith("sweep:")]
    assert "status=success reason_code=None" in sweep  # the sweep scan itself went fine


def test_the_json_form_of_status_keeps_its_shape(where, refused):
    for row in status_json(where)["modules"]:
        assert set(row) <= {
            "name",
            "trigger",
            "cadence_s",
            "state",
            "state_problem",
            "health",
            "age_s",
        }


# --- the neighbours of the engine ----------------------------------------------------------------


def test_asks_relay_check_starts_no_worker_lock_or_state(where, monkeypatch):
    calls: list[str] = []

    def record(name):
        def inner(*args, **kw):
            calls.append(name)
            raise AssertionError(name)

        return inner

    monkeypatch.setattr(subprocess, "Popen", record("worker"))
    monkeypatch.setattr(schedule, "tick_lock", record("lock"))
    monkeypatch.setattr(worker, "run_tick", record("tick"))
    monkeypatch.setattr(state, "write_module_state", record("state write"))
    monkeypatch.setattr(state, "read_module_state", record("state read"))
    report = where.root / "r.md"
    report.write_text("ok\n")
    payload = {
        "asks": [],
        "ask_coverage": {"complete": True, "unknown_rows": []},
        "scope": {"runs": ["run_000000000001"], "root": str(where.root)},
        "sources": [],
        "report_path": str(report),
    }
    monkeypatch.setattr(relay, "run_sweep", lambda *a, **k: (payload, ""))
    monkeypatch.setattr(
        asks_commands, "_resolve_run", lambda opt: ("run_000000000001", "")
    )

    result = CliRunner().invoke(
        main,
        ["asks", "relay", "--check", "--ledger", str(where.root / "asks.json")],
    )

    assert result.exit_code == 1, result.stderr  # a complete empty scan, as before
    assert calls == []
    assert not (where.xdg / "superclaude" / "engine").exists()


def test_asks_outstanding_is_listed_by_the_real_group_and_keeps_the_engine_untouched(
    where, monkeypatch
):
    """Issue 989: ``superclaude asks outstanding`` is a command run at existing moments, not a tick
    module: it starts no worker, takes no tick lock and writes no engine state; its only state is the
    last-shown file under ``decisions-view``. (This file has no list of the asks commands; the two
    command-list pins are in ``tests/asks/test_asks.py``.)"""
    from superclaude.cli.asks import decision_store

    coord = where.root.parent / "Coordinator"
    (coord / ".dev" / "decisions").mkdir(parents=True)
    (coord / ".dev" / "decisions" / "Coordinator.jsonl").touch()
    for writable in (coord, where.xdg, where.ledger):
        assert (
            where.root.parent.resolve() in writable.resolve().parents
        )  # under tmp_path
    listing = "\n\n".join(
        f"worktree {path}\nHEAD {'0' * 40}\nbranch refs/heads/{branch}"
        for path, branch in ((where.root, "master"), (coord, "Coordinator"))
    )

    def git(argv):
        if argv[2:] == ["worktree", "list", "--porcelain"]:
            return 0, listing + "\n"
        return 0, "https://github.com/IronbellyOrg/IronClaude.git\n"

    monkeypatch.setattr(decision_store, "default_git_runner", git)
    monkeypatch.chdir(where.root)
    calls: list[str] = []

    def record(name):
        def inner(*args, **kw):
            calls.append(name)
            raise AssertionError(name)

        return inner

    monkeypatch.setattr(subprocess, "Popen", record("worker"))
    monkeypatch.setattr(schedule, "tick_lock", record("lock"))
    monkeypatch.setattr(worker, "run_tick", record("tick"))
    monkeypatch.setattr(state, "write_module_state", record("state write"))

    checks = [
        CliRunner().invoke(main, ["asks", "outstanding", "--if-changed"])
        for _ in range(2)
    ]
    request = CliRunner().invoke(main, ["asks", "outstanding"])

    assert [(c.exit_code, c.output.split()[:2]) for c in checks] == [
        (0, ["outstanding:", "empty"]),
        (0, ["outstanding:", "unchanged"]),
    ]
    assert (request.exit_code, request.output) == (0, "No outstanding decisions.\n")
    assert calls == []
    assert not (where.xdg / "superclaude" / "engine").exists()
    assert (where.xdg / "superclaude" / "decisions-view").is_dir()
    assert (
        where.ledger.read_bytes() == LEDGER_BYTES
    )  # a read command never writes the Run ledger


def test_a_module_that_always_degrades_gets_at_most_two_attempts_per_cycle(where):
    spec = fake_modules.spec_for("degraded")
    key = state.root_key(where.root)
    base = datetime(2026, 1, 1, tzinfo=timezone.utc)
    attempts: dict[str, int] = {}
    for minute in range(21):  # a tick every 60 s for 20 minutes of an injected clock
        stamp = base + timedelta(seconds=60 * minute)
        for due, retry in worker.plan_tick([spec], key, where.xdg, stamp):
            final = worker.run_attempt(
                due,
                fake_modules.M_degraded,
                key=key,
                root=where.root,
                state_home=where.xdg,
                retry=retry,
                deadline_cap=time.monotonic() + 60,
                clock=lambda stamp=stamp: stamp,
            )
            attempts[final.cycle_started_at] = (
                attempts.get(final.cycle_started_at, 0) + 1
            )
            assert final.status == "degraded"
            assert final.last_complete_scan_at is None  # only success moves it
    assert len(attempts) >= 4  # a new cycle every 300 s
    assert max(attempts.values()) == 2  # the first attempt and one retry, never a third
