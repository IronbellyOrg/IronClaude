"""``run_workspace``: one tick per project of a workspace (issue 1561, task 4).

Most tests inject the runner, the finder and the clocks; the overlap and per-project-folder tests run the
real ``run_tick`` through ``fake_modules``. No test starts Orca: the ``ws`` fixture points
``ORCA_CLI_COMMAND`` at a missing file.
"""

from __future__ import annotations

import json
import os
from datetime import datetime, timedelta, timezone
from pathlib import Path

import pytest
from click.testing import CliRunner

from superclaude.cli.engine import workspace as wsmod
from superclaude.cli.engine.cli import engine_group
from superclaude.cli.engine.registry import TICK_BUDGET_S, TICK_OVERHEAD_S
from superclaude.cli.engine.schedule import tick_lock
from superclaude.cli.engine.state import (
    ModuleState,
    module_state_path,
    root_key,
    write_module_state,
)
from superclaude.cli.engine.worker import TickResult, UntrustedCwd, run_tick
from superclaude.cli.engine.workspace import run_workspace

from .fake_modules import spec_for
from .test_worker import ENV, trusted_root_or_skip

SHA = "0123456789abcdef0123456789abcdef01234567"
T0 = datetime(2026, 12, 20, 12, 0, tzinfo=timezone.utc)
LONG_AGO = "2026-01-01T00:00:00Z"


@pytest.fixture
def ws(tmp_path, monkeypatch):
    """A workspace folder, an empty state home and a home with no exclude file."""
    xdg = tmp_path / "xdg"
    xdg.mkdir()
    monkeypatch.setenv("XDG_STATE_HOME", str(xdg))
    monkeypatch.setenv("HOME", str(tmp_path / "home"))
    monkeypatch.setenv("ORCA_CLI_COMMAND", str(tmp_path / "no-orca"))
    root = tmp_path / "workspaces"
    root.mkdir()
    return root


@pytest.fixture(autouse=True)
def no_user_site(monkeypatch):
    import site

    monkeypatch.setattr(site, "ENABLE_USER_SITE", False)


def make_checkout(parent: Path, name: str) -> Path:
    folder = parent / name
    (folder / ".git").mkdir(parents=True)
    (folder / ".git" / "HEAD").write_text(SHA + "\n", encoding="utf-8")
    return folder


def snapshot(folder: Path) -> dict[str, bytes | None]:
    return {
        str(p.relative_to(folder)): (p.read_bytes() if p.is_file() else None)
        for p in sorted(folder.rglob("*"))
    }


def put_record(home: Path, root: Path, last: str | None, status="success") -> None:
    key = root_key(root.resolve())
    write_module_state(
        module_state_path(key, "sweep", home),
        ModuleState(
            module_id="sweep",
            root_key=key,
            attempt_id="t",
            started_at=LONG_AGO,
            cycle_started_at=LONG_AGO,
            status=status,
            finished_at=LONG_AGO,
            last_complete_scan_at=last,
        ),
    )


class Clock:
    def __init__(self) -> None:
        self.t = 0.0

    def __call__(self) -> float:
        return self.t


class Runner:
    """Records each call as ``(folder name, term_after_s)``; ``cost`` moves the fake clock, ``status`` is the answer."""

    def __init__(self, clock=None, cost=None, status=None, raises=None) -> None:
        self.clock, self.cost = clock, cost or {}
        self.status, self.raises = status or {}, raises or {}
        self.calls: list[tuple[str, float]] = []
        self.envs: list[dict[str, str] | None] = []

    def __call__(self, root, **kw):
        name = Path(root).name
        self.calls.append((name, kw.get("term_after_s")))
        self.envs.append(kw.get("env"))
        if self.clock is not None:
            self.clock.t += self.cost.get(name, 0.0)
        if name in self.raises:
            raise self.raises[name]
        return TickResult(self.status.get(name, "nothing_due"))

    @property
    def names(self) -> list[str]:
        return [n for n, _ in self.calls]


class Finder:
    """A stand-in for ``discover``: fixed roots, an optional Orca state, an optional clock step."""

    def __init__(self, roots, orca=None, clock=None, spend=0.0) -> None:
        self.roots, self.orca = roots, orca
        self.clock, self.spend = clock, spend

    def __call__(self, workspace, on_orca=None):
        if self.clock is not None:
            self.clock.t += self.spend
        if self.orca and on_orca:
            on_orca(self.orca)
        return list(self.roots)


def run(ws, runner, **kw):
    # with the registry's modules: the cron line's one module, a 100 s cap per project
    kw.setdefault("only", "sweep" if kw.get("specs") is None else None)
    kw.setdefault("specs", None)
    kw.setdefault("refs", None)
    kw.setdefault("state_home", ws.parent / "xdg")
    return run_workspace(ws, runner=runner, **kw)


def never(*args, **kw):
    raise AssertionError("run_tick must not be called")


# --- nothing to scan ---------------------------------------------------------------------------


def test_zero_projects_and_a_missing_or_symlinked_workspace_touch_nothing(
    ws, tmp_path, capsys
):
    outside = tmp_path / "outside"
    make_checkout(outside, "real")
    link = tmp_path / "link"
    link.symlink_to(outside, target_is_directory=True)
    xdg = tmp_path / "xdg"
    before = snapshot(tmp_path)
    cases = [
        (ws, wsmod.NO_PROJECT),  # an empty folder
        (tmp_path / "missing", wsmod.NO_WORKSPACE),
        (link, wsmod.NO_WORKSPACE),  # a symlink, though a checkout lies behind it
    ]
    for workspace, status in cases:
        result = run_workspace(
            workspace,
            only=None,
            specs=None,
            refs=None,
            state_home=xdg,
            runner=never,
        )
        assert result.status == status
        assert result.failed is False
        assert result.projects == () and result.deferred == ()
    assert (
        snapshot(tmp_path) == before
    )  # not a state folder, lock, report or memory file
    assert capsys.readouterr().err == ""


def test_an_unreadable_exclude_file_scans_nothing_and_fails(ws, tmp_path, capsys):
    (tmp_path / "home" / ".aidev" / "engine-exclude").mkdir(
        parents=True
    )  # a folder, not a file
    make_checkout(ws, "a")
    before = snapshot(tmp_path)
    result = run(ws, never)
    assert result.status == wsmod.EXCLUDE_UNREADABLE and result.failed is True
    assert snapshot(tmp_path) == before
    assert capsys.readouterr().err == ""


# --- order and budget --------------------------------------------------------------------------


def test_projects_with_no_complete_scan_go_first_then_the_oldest(ws, tmp_path):
    xdg = tmp_path / "xdg"
    folders = {n: make_checkout(ws, n) for n in "abcd"}
    put_record(xdg, folders["a"], "2026-01-02T00:00:00Z")
    put_record(xdg, folders["b"], "2026-01-01T00:00:00Z")
    put_record(
        xdg, folders["d"], None, status="failed"
    )  # a record, but no complete scan (M10)
    runner = Runner()
    result = run(ws, runner)
    assert runner.names == ["c", "d", "b", "a"]
    assert result.candidates == 4 and result.failed is False


def test_the_budget_is_shared_and_a_project_is_not_started_with_under_20_seconds(ws):
    for n in "abc":
        make_checkout(ws, n)
    clock = Clock()
    runner = Runner(clock, cost={"a": 100.0, "b": 135.0})
    result = run(ws, runner, clock=clock)
    usable = TICK_BUDGET_S - TICK_OVERHEAD_S
    assert usable == 270.0
    assert runner.calls == [
        ("a", 100.0),
        ("b", 100.0),
    ]  # 270 - 100 - 35, then 100 s of cap
    assert [Path(r).name for r in result.deferred] == ["c"]
    assert [Path(p.root).name for p in result.projects] == ["a", "b"]


@pytest.mark.parametrize(
    ("spent", "started"),
    [(215.0, True), (215.5, False), (240.0, False)],  # 270 - spent - 35 against 20
)
def test_a_slow_discovery_spends_part_of_the_budget(ws, spent, started):
    a = make_checkout(ws, "a")
    clock = Clock()
    runner = Runner(clock)
    result = run(ws, runner, clock=clock, find=Finder([a], clock=clock, spend=spent))
    if started:
        assert runner.calls == [("a", 20.0)]
        assert result.deferred == ()
        assert result.status == wsmod.RAN
    else:
        assert runner.calls == []  # no run_tick for a project that would get under 20 s
        assert [Path(r).name for r in result.deferred] == ["a"]
        assert result.status == wsmod.DEFERRED  # nothing ran, so not "ran"


def test_without_a_module_the_cap_is_the_sum_of_every_tick_module_timeout(ws):
    from superclaude.cli.engine import registry

    total = sum(s.timeout_s for s in registry.modules() if s.trigger == "engine-tick")
    assert (
        total > wsmod.SWEEP_TERM_S
    )  # asks and coord_watch run after the sweep in one worker
    make_checkout(ws, "a")
    runner = Runner()
    run(ws, runner, only=None, clock=Clock())
    usable = TICK_BUDGET_S - TICK_OVERHEAD_S
    assert runner.calls == [("a", min(total, usable - wsmod.PROJECT_OVERHEAD_S))]
    only_sweep = Runner()
    run(ws, only_sweep, only="sweep", clock=Clock())
    assert only_sweep.calls == [("a", wsmod.SWEEP_TERM_S)]
    # a module that needs the sweep runs it first in the same worker: both timeouts count
    by_name = {s.name: s for s in registry.modules()}
    for name, spec in by_name.items():
        if spec.trigger == "engine-tick" and "sweep" in spec.needs:
            needing = Runner()
            run(ws, needing, only=name, clock=Clock())
            want = by_name["sweep"].timeout_s + spec.timeout_s
            assert needing.calls == [("a", want)], name


def test_a_project_that_uses_most_of_the_budget_defers_every_later_one(ws):
    for n in "abc":
        make_checkout(ws, n)
    clock = Clock()
    runner = Runner(clock, cost={"a": 240.0})
    result = run(ws, runner, clock=clock)
    assert runner.names == ["a"]
    assert [Path(r).name for r in result.deferred] == ["b", "c"]


# --- exclusion, failure and overlap ------------------------------------------------------------


def test_an_excluded_clone_is_never_ticked(ws, tmp_path):
    make_checkout(ws, "a")
    b = make_checkout(ws, "b")
    exclude = tmp_path / "home" / ".aidev" / "engine-exclude"
    exclude.parent.mkdir(parents=True)
    exclude.write_text(f"{b.resolve()}\n", encoding="utf-8")
    runner = Runner()
    result = run(ws, runner)
    assert runner.names == ["a"] and result.candidates == 1


@pytest.mark.parametrize("inside_workspace", [True, False])
def test_discovery_never_runs_an_orca_found_in_the_controllers_own_folder(
    ws, tmp_path, monkeypatch, inside_workspace
):
    """A controller started from a checkout must not run that checkout's ``orca`` (issue 1561 review)."""
    trusted_root_or_skip()
    home = make_checkout(ws, "a")
    # the controller's folder is a checkout of the workspace, or one outside it
    folder = home if inside_workspace else make_checkout(tmp_path, "elsewhere")
    marker = tmp_path / "ran-the-checkout-orca"
    planted = folder / "orca-ide"
    # an absolute ``touch``: the planted file runs with the test's one-folder PATH
    planted.write_text(
        f"#!/bin/sh\n/bin/touch {marker}\necho '{{}}'\n", encoding="utf-8"
    )
    planted.chmod(0o755)
    monkeypatch.delenv("ORCA_CLI_COMMAND")  # the default lookup: orca-ide, on PATH
    trusted = (
        tmp_path / "trusted-bin"
    )  # an empty folder: no Orca anywhere but the planted one
    trusted.mkdir()
    monkeypatch.setenv("PATH", os.pathsep.join([".", str(folder), str(trusted)]))
    monkeypatch.chdir(folder)
    states: list[str] = []
    found = wsmod.discover(
        ws,
        on_orca=states.append,
        runner=wsmod._isolated_orca(ws),
    )
    assert not marker.exists()
    assert states == ["missing"]  # no trusted Orca on the filtered PATH
    assert [p.name for p in found] == ["a"]  # the folder scan still works


def test_discovery_keeps_an_orca_installed_under_a_controller_folder_that_is_no_checkout(
    ws, tmp_path, monkeypatch
):
    """A cron job starts in the home folder: its own installations stay on the path (issue 1561 review)."""
    trusted_root_or_skip()
    make_checkout(ws, "a")
    home = tmp_path / "cronhome"
    shim = home / ".local" / "bin"
    shim.mkdir(parents=True)
    marker = tmp_path / "ran-the-home-orca"
    installed = shim / "orca-ide"
    installed.write_text(
        f'#!/bin/sh\n/bin/touch {marker}\necho \'{{"ok": true, "result": {{"repos": []}}}}\'\n',
        encoding="utf-8",
    )
    installed.chmod(0o755)
    monkeypatch.delenv("ORCA_CLI_COMMAND")
    monkeypatch.setenv("PATH", str(shim))
    monkeypatch.chdir(home)
    states: list[str] = []
    wsmod.discover(ws, on_orca=states.append, runner=wsmod._isolated_orca(ws))
    assert states == ["ok"] and marker.exists()


def test_discovery_also_distrusts_the_repository_around_a_nested_checkout(
    ws, tmp_path, monkeypatch
):
    """A controller started in a submodule or nested clone: the enclosing repository is untrusted too."""
    trusted_root_or_skip()
    make_checkout(ws, "a")
    outer = make_checkout(tmp_path, "outer")
    inner = outer / "inner"
    inner.mkdir()
    (inner / ".git").write_text("gitdir: ../.git/modules/inner\n", encoding="utf-8")
    bin_dir = outer / "bin"
    bin_dir.mkdir()
    marker = tmp_path / "ran-the-enclosing-orca"
    planted = bin_dir / "orca-ide"
    planted.write_text(
        f"#!/bin/sh\n/bin/touch {marker}\necho '{{}}'\n", encoding="utf-8"
    )
    planted.chmod(0o755)
    trusted = tmp_path / "trusted-bin"
    trusted.mkdir()
    monkeypatch.delenv("ORCA_CLI_COMMAND")
    monkeypatch.setenv("PATH", os.pathsep.join(["../bin", str(bin_dir), str(trusted)]))
    monkeypatch.chdir(inner)
    states: list[str] = []
    wsmod.discover(ws, on_orca=states.append, runner=wsmod._isolated_orca(ws))
    assert not marker.exists()
    assert states == ["missing"]


def test_every_project_worker_gets_the_environment_filtered_against_the_launch_checkout(
    ws, tmp_path, monkeypatch
):
    """Not only discovery: ``run_tick`` filters its own project, so the launch checkout must come from here."""
    a, b = make_checkout(ws, "a"), make_checkout(ws, "b")
    launch = make_checkout(tmp_path, "launch")
    trusted = tmp_path / "trusted-bin"
    trusted.mkdir()
    monkeypatch.setenv("ORCA_CLI_COMMAND", str(launch / "orca"))
    monkeypatch.setenv(
        "PATH", os.pathsep.join([".", str(launch / "bin"), str(trusted)])
    )
    monkeypatch.chdir(launch)
    runner = Runner()
    run(ws, runner, find=Finder([a, b]))
    assert runner.names == ["a", "b"]
    for env in runner.envs:
        assert env is not None
        assert env["PATH"] == str(trusted)  # nothing under the launch checkout is left
        assert "ORCA_CLI_COMMAND" not in env


def test_a_workers_python_path_and_orca_identity_do_not_leak_from_other_checkouts(
    ws, tmp_path, monkeypatch
):
    """``run_tick`` carries ``PYTHONPATH`` as it finds it; it must find only trusted entries (issue 1561 review)."""
    from superclaude.cli.engine.worker import WORKER_PATH_VAR, _worker_env

    a, b = make_checkout(ws, "a"), make_checkout(ws, "b")
    launch = make_checkout(tmp_path, "launch")
    libs = tmp_path / "trusted-libs"
    libs.mkdir()
    monkeypatch.setenv(
        "PYTHONPATH",
        os.pathsep.join(["src", str(launch / "libs"), str(b / "lib"), str(libs)]),
    )
    monkeypatch.setenv("ORCA_AGENT_SESSION_ID", "term-of-another-project")
    monkeypatch.setenv("ORCA_TERMINAL_HANDLE", "term_other")
    monkeypatch.chdir(launch)  # the relative ``src`` is the launch checkout's
    runner = Runner()
    run(ws, runner, find=Finder([a, b]))
    for env in runner.envs:
        assert env is not None
        assert env["PYTHONPATH"] == str(libs)
        assert "ORCA_AGENT_SESSION_ID" not in env and "ORCA_TERMINAL_HANDLE" not in env
        # what the worker finally carries, after ``run_tick``'s own filter of its project
        assert _worker_env(env, a)[WORKER_PATH_VAR] == str(libs)


def test_a_project_whose_tick_raises_is_reported_and_the_others_still_run(ws):
    for n in "abc":
        make_checkout(ws, n)
    runner = Runner(raises={"b": UntrustedCwd("root_holds_cwd")})
    result = run(ws, runner)
    assert runner.names == ["a", "b", "c"]
    by = {Path(p.root).name: p for p in result.projects}
    assert by["b"].status == wsmod.CONTROLLER_FAILED and by["b"].error == "UntrustedCwd"
    assert by["a"].status == "nothing_due" and by["c"].status == "nothing_due"
    assert result.failed is True


def test_a_busy_project_is_skipped_and_the_next_one_starts(ws, tmp_path):
    trusted_root_or_skip()
    xdg = tmp_path / "xdg"
    a = make_checkout(ws, "a")
    outside = tmp_path / "outside"
    b = make_checkout(outside, "b")
    (ws / "link").symlink_to(
        b, target_is_directory=True
    )  # b is reached through a symlinked child

    def real(root, **kw):
        kw.pop("env")  # the worker tests run with their own environment
        return run_tick(root, env=ENV, **kw)

    with tick_lock(root_key(b.resolve()), xdg):  # the key of the resolved folder
        result = run(
            ws,
            real,
            specs=[spec_for("reports")],
            refs=["fake_modules:S_reports"],
        )
    by = {p.root: p.status for p in result.projects}
    assert by == {str(a.resolve()): "ran", str(b.resolve()): "skipped_overlap"}
    assert result.failed is False


def test_each_project_keeps_its_own_state_and_report_folders(ws, tmp_path):
    trusted_root_or_skip()
    xdg = tmp_path / "xdg"
    folders = [make_checkout(ws, n) for n in "ab"]

    def real(root, **kw):
        kw.pop("env")  # the worker tests run with their own environment
        return run_tick(root, env=ENV, **kw)

    result = run(ws, real, specs=[spec_for("reports")], refs=["fake_modules:S_reports"])
    assert [p.status for p in result.projects] == ["ran", "ran"]
    keys = {root_key(f.resolve()) for f in folders}
    assert len(keys) == 2
    engine = xdg / "superclaude" / "engine"
    assert sorted(p.name for p in engine.iterdir()) == sorted(
        [*keys, f"workspace-{root_key(ws.resolve())}.json"]
    )
    for f in folders:
        assert (engine / root_key(f.resolve()) / "fake" / "state.json").is_file()
        report = json.loads((f / ".dev" / "sweeps" / "latest.json").read_text())
        assert report == {
            "root": str(f.resolve())
        }  # each report names its own checkout
    assert not (ws / ".dev").exists()  # nothing at workspace level


def test_a_workspace_tick_wakes_only_the_project_with_a_coordinator_run(
    tmp_path, monkeypatch
):
    """Issue 1347, stage 2: one wake per tick, to the project whose origin has a ``COORD-<RepoName>`` Run.

    Two projects, the real ``run_workspace``, the real ``run_tick`` and the real ``coord_watch`` module.
    The lab's fake Orca lists one Run, ``COORD-IronClaude``, and records every call; its ``git`` answers
    ``IronClaude`` for the project ``mine`` and ``Other`` for the project ``other``. No real send runs.
    """
    from .test_quiet_tick import BASE, NEW_ROW, REFS, Lab

    trusted_root_or_skip()
    (tmp_path / "lab").mkdir()
    lab = Lab(tmp_path / "lab", monkeypatch)
    (lab.bin / "git").write_text(
        '#!/bin/sh\necho "$0 $@" >> "$SHIM_LOG"\n'  # $2 is the project folder of ``-C``
        'case "$2" in */other) echo "https://github.com/IronbellyOrg/Other.git";;\n'
        '*) echo "https://github.com/IronbellyOrg/IronClaude.git";; esac\n'
    )
    workspace = tmp_path / "workspaces"
    workspace.mkdir()
    mine, other = make_checkout(workspace, "mine"), make_checkout(workspace, "other")

    def real(root, **kw):
        kw.pop("env")  # the worker tests run with their own environment
        return run_tick(root, env=dict(os.environ), **kw)

    def tick(rows):
        lab.script.write_text(json.dumps({"rows": rows}))
        lab.mode.write_text("accept")
        lab.k += 1
        moment = lab.base + timedelta(seconds=400 * lab.k)  # every module is due again
        return run_workspace(
            workspace,
            only=None,
            specs=lab.specs,
            refs=REFS,
            state_home=lab.xdg,
            now=lambda: moment,
            runner=real,
            find=Finder([mine, other]),
            log=lambda line: None,
        )

    def watch(result, folder):
        [project] = [p for p in result.projects if p.root == str(folder.resolve())]
        row = next(m for m in project.modules if m["name"] == "coord_watch")
        return row["status"], row["reason_code"]

    def seeded(folder):
        state_file = module_state_path(
            root_key(folder.resolve()), "coord_watch", lab.xdg
        )
        return (state_file.parent / "watch.json").is_file()

    seed = tick(BASE)
    assert lab.sent() == []  # a first scan wakes nobody
    assert watch(seed, mine) == ("success", None)
    assert watch(seed, other) == ("degraded", "run_mismatch")

    changed = tick(NEW_ROW)  # both projects see the new row

    [event] = lab.sent()  # one wake for the whole tick, not one per project
    assert [c["row_id"] for c in event["payload"]["changes"]] == ["orca:d2"]
    assert watch(changed, mine) == ("success", None)
    assert watch(changed, other) == ("degraded", "run_mismatch")  # and nothing sent
    # the other project's watcher never got a baseline
    assert seeded(mine) and not seeded(other)
    tick(NEW_ROW)  # nothing changed since
    assert len(lab.sent()) == 1
    # each tick looked the Run up once per project, and read each origin once
    assert len(lab.reads()) == 6
    origins = [f"{lab.bin / 'git'} -C {p.resolve()} remote get-url origin" for p in (mine, other)]  # fmt: skip
    assert sorted(lab.git()) == sorted(origins * 3)


# --- the quiet log -----------------------------------------------------------------------------


def memory(ws: Path) -> Path:
    return (
        ws.parent
        / "xdg"
        / "superclaude"
        / "engine"
        / f"workspace-{root_key(ws.resolve())}.json"
    )


def test_an_unchanged_set_and_orca_state_write_no_line_and_no_file_change(ws):
    roots = [make_checkout(ws, "a"), make_checkout(ws, "b")]
    lines: list[str] = []
    finder = Finder(roots, orca="ok")
    run(ws, Runner(), find=finder, log=lines.append, now=lambda: T0)
    assert len(lines) == 1 and "set_changed" in lines[0]
    first = (memory(ws).read_bytes(), memory(ws).stat().st_mtime_ns)
    lines.clear()
    run(
        ws,
        Runner(),
        find=finder,
        log=lines.append,
        now=lambda: T0 + timedelta(seconds=3599),
    )
    assert lines == []
    assert (memory(ws).read_bytes(), memory(ws).stat().st_mtime_ns) == first


def test_a_new_clone_writes_exactly_one_line(ws):
    a, b = make_checkout(ws, "a"), make_checkout(ws, "b")
    lines: list[str] = []
    run(ws, Runner(), find=Finder([a]), log=lines.append, now=lambda: T0)
    lines.clear()
    run(ws, Runner(), find=Finder([a, b]), log=lines.append, now=lambda: T0)
    assert len(lines) == 1 and "projects=2" in lines[0]


def test_a_project_that_ran_writes_one_line_only_when_its_tick_returns_ran(ws):
    a, b = make_checkout(ws, "a"), make_checkout(ws, "b")
    finder = Finder([a, b])
    lines: list[str] = []
    run(ws, Runner(), find=finder, log=lines.append, now=lambda: T0)
    lines.clear()
    run(ws, Runner(status={"b": "ran"}), find=finder, log=lines.append, now=lambda: T0)
    assert len(lines) == 1 and str(b.resolve()) in lines[0]
    lines.clear()
    run(
        ws,
        Runner(status={"a": "skipped_overlap"}),
        find=finder,
        log=lines.append,
        now=lambda: T0,
    )
    assert lines == []  # a skipped or idle project says nothing


def test_orca_failing_after_ok_writes_one_line_and_missing_is_silent(ws):
    a = make_checkout(ws, "a")
    lines: list[str] = []

    def go(orca):
        lines.clear()
        run(ws, Runner(), find=Finder([a], orca=orca), log=lines.append, now=lambda: T0)

    go("ok")
    assert len(lines) == 1
    go("ok")
    assert lines == []
    go("failed")
    assert len(lines) == 1 and "orca_failed" in lines[0]
    go("failed")
    assert lines == []
    go("missing")  # no Orca at all keeps the remembered state
    assert lines == []


def test_the_first_ok_after_a_run_with_no_orca_is_remembered_without_a_line(ws):
    a = make_checkout(ws, "a")
    lines: list[str] = []

    def go(orca):
        lines.clear()
        run(
            ws,
            Runner(),
            find=Finder([a], orca=orca),
            log=lines.append,
            now=lambda: T0,
        )

    go("missing")  # the first run: one line for the new set, no Orca state remembered
    assert len(lines) == 1
    go("ok")  # remembered, but it is not a change between ok and failed
    assert lines == []
    go("failed")
    assert len(lines) == 1 and "orca_failed" in lines[0]


def test_a_line_comes_once_an_hour_while_there_are_projects(ws):
    a = make_checkout(ws, "a")
    lines: list[str] = []
    finder = Finder([a])
    run(ws, Runner(), find=finder, log=lines.append, now=lambda: T0)
    lines.clear()
    later = T0 + timedelta(seconds=3600)
    run(ws, Runner(), find=finder, log=lines.append, now=lambda: later)
    assert len(lines) == 1 and "hourly" in lines[0]
    lines.clear()
    run(
        ws,
        Runner(),
        find=finder,
        log=lines.append,
        now=lambda: later + timedelta(seconds=60),
    )
    assert lines == []


def test_a_workspace_that_empties_is_logged_once_and_then_stays_quiet(ws):
    a = make_checkout(ws, "a")
    lines: list[str] = []
    run(ws, Runner(), find=Finder([a]), log=lines.append, now=lambda: T0)
    lines.clear()
    result = run(ws, never, find=Finder([]), log=lines.append, now=lambda: T0)
    assert result.status == wsmod.NO_PROJECT
    assert len(lines) == 1 and "projects=0" in lines[0]
    lines.clear()
    run(
        ws,
        never,
        find=Finder([]),
        log=lines.append,
        now=lambda: T0 + timedelta(hours=5),
    )
    assert lines == []


def test_a_workspace_that_was_always_empty_leaves_no_memory_file(ws):
    run(ws, never, find=Finder([]), log=lambda line: None, now=lambda: T0)
    assert not memory(ws).exists()


def test_the_default_log_goes_to_stderr(ws, capsys):
    make_checkout(ws, "a")
    run(ws, Runner())
    err = capsys.readouterr().err
    assert err.count("[engine workspace]") == 1


def test_a_workspace_whose_only_project_failed_is_not_nothing_due(
    tmp_path, monkeypatch
):
    from superclaude.cli.engine.workspace import ProjectResult, WorkspaceResult

    result = WorkspaceResult(
        "ran",
        str(tmp_path),
        candidates=1,
        projects=(ProjectResult(str(tmp_path), "controller_failed"),),
        failed=True,
    )
    monkeypatch.setattr(wsmod, "run_workspace", lambda *a, **k: result)
    out = CliRunner().invoke(engine_group, ["tick", "--workspace", str(tmp_path)])
    assert json.loads(out.stdout)["status"] == "failed"
