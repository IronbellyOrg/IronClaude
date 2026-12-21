ce70b4dda58c8437712f44875cdfa5f70e99949f
Review one task for spec compliance.

Task brief: 
## Task 4: Add the sequential workspace controller in `workspace.py`

Depends on: Task 2, Task 3

Create `src/superclaude/cli/engine/workspace.py` and `tests/engine/test_workspace.py`. `run_workspace(workspace, *, only, specs, refs, state_home=None, now=utc_now, clock=time.monotonic, runner=run_tick, find=discover, log=...)` returns a result object that Task 5 prints. It calls the existing `run_tick` in `src/superclaude/cli/engine/worker.py` once per root and changes neither `run_tick` nor `src/superclaude/cli/engine/schedule.py`: each root keeps its own `tick.lock`, state folder `engine/<sha256(resolved root)>/` and reports in `<root>/.dev/sweeps`, and there is no outer lock.

Rules, from the source sections "Zero projects", "Sharing the 240 s budget" and "State and report scoping":
- Take the start time before discovery. The invocation's usable time is `TICK_BUDGET_S - TICK_OVERHEAD_S` (210 s, from `src/superclaude/cli/engine/registry.py:19-20`); a slow Orca call spends part of it.
- `NoWorkspace` gives status `no_workspace`; `ExcludeUnreadable` gives `exclude_unreadable` with the failed flag set (M2: nothing is scanned); an empty candidate list gives `no_project`. All three return before any `run_tick`, `tick_lock`, state folder, lock or report exists.
- Order candidates by the `last_complete_scan_at` of their `sweep` module record (read with `read_module_state(module_state_path(root_key(root), "sweep", state_home))`, which creates nothing), ascending; an absent record and a record whose `last_complete_scan_at` is `None` (only a `success` sets it) both go first, so `None` is never compared with text (M10); ties by path.
- For each project in that order, `term_after_s = min(100, remaining - 35)` (the sweep timeout, and 30 s overhead plus the 5 s kill grace). Start no project when that value is under 20 and report it and every later project as `deferred`. Pass `term_after_s` to `run_tick`; leave `kill_grace_s` at its default.
- A `skipped_overlap` result is reported and the next project starts at once. An exception from one project's `run_tick` (including `UntrustedCwd`) is recorded for that project as `controller_failed` with the exception class name only, the loop continues, and the result carries a failed flag for Task 5's exit code.
- Quiet log (source "Zero projects"): write one stderr line through `log` only when the sorted set of discovered roots differs from the remembered one, when the Orca state from `on_orca` changes between `ok` and `failed`, when a project's `run_tick` returns `ran` (M4: the controller learns that a scan started only then, because `plan_tick` decides inside `run_tick`), and at most once an hour while the set is non-empty. Remember the set, the Orca state and the last-logged time in one small file `engine/workspace-<sha256(resolved workspace)>.json` under `state_base`, written with the existing atomic writer under `private_umask` and only when it changes and the set is non-empty or the file already exists, so a workspace that has always been empty creates no file.

Acceptance criteria (ids Ti.ACk in source order):
T4.AC1: With zero projects and with a missing or symlinked workspace, a test shows `run_tick` is never called, the state home tree is unchanged byte for byte and stderr stays empty (source test A1).
T4.AC2: Ordering test: with records for two projects, none for a third and a record with `last_complete_scan_at` `None` for a fourth (M10), the third and fourth (by path) are scanned first, then the older of the two.
T4.AC3: Budget test with an injected clock and a fake runner (source test A4): the first project consumes 100 s, the second is still started with `term_after_s == 75`, and after the second has used its time the third is `deferred` and `run_tick` is not called for it; a start with under 20 s of cap never happens.
T4.AC4: Overlap test: with the real `tick_lock` held on one project's key, the controller reports `skipped_overlap` for it and still scans the next project; the key of a project reached through a symlinked child equals `root_key` of its resolved folder.
T4.AC5: Exclude test (A7, M3): with an exclude file naming one of two ready clones, a real `run_workspace` run calls `run_tick` only for the other.
T4.AC6: A project whose `run_tick` raises `UntrustedCwd` is reported `controller_failed` and the others still run; a real run through `fake_modules` in `tests/engine` leaves distinct state folders and distinct `.dev/sweeps` report folders per project and nothing keyed by the workspace except the `workspace-<hash>.json` file.
T4.AC7: Quiet-log tests: an unchanged set and Orca state write no line and no file change; adding a clone, a project result `ran` (M4), an Orca `failed` after `ok`, and the one-hour mark each write exactly one line.
T4.AC8: `workspace.py` imports nothing from `superclaude.cli.sweep` or `superclaude.cli.asks`; `tests/engine/test_import_boundaries.py` passes.
Global constraints: 
## Constraints

- Changes stay in this repository. The Coder startup template (`aidev-startup`, block `aidev02-engine-tick`) is a separate pull request in another repository and is not edited here; its test (A9 of the source) is out of scope, and Task 6 only writes the handoff text for it.
- `--root` keeps its exact behaviour, so the old cron line works on the new build. Project scope in `src/superclaude/cli/sweep/scope.py` is not widened to the workspace, and old `engine-root` state and reports are not deleted.
- New engine files (`discover.py`, `workspace.py`) must not import `superclaude.cli.sweep` or `superclaude.cli.asks`; `tests/engine/test_import_boundaries.py` enforces this for every file in `src/superclaude/cli/engine/`.
- Projects run one after another. Parallel scans are an unresolved decision of the source and are not built.
- Nothing writes `.dev/sweeps/` into a foreign repository's `.git/info/exclude`; the source marks that write as needing the owner's decision, so it is not built and reports in foreign repositories may show as untracked files.
- The per-project cap of the source (`term_after_s` of at most 100 s) also bounds the `asks` and `coord_watch` modules that run after the sweep in the same project tick (their timeouts are 45 s and 60 s). One worker deadline (at most 105 s) covers all three modules, so a project whose sweep always runs to the cap has those two cut every cycle, not only once (M12); stage one runs `--module sweep` only, so none is cut yet. This follows the source formula and is recorded here so a reviewer does not read it as a defect of the tasks.
- The Orca `repo list --json` reply shape (an `ok` envelope holding a `repos` list whose rows carry `kind` and a folder `path`) is taken from the source and was not observed from a live Orca, because a worker cannot call Orca. Task 3 treats any other shape as an Orca failure.
Start sha: ce70b4dda58c8437712f44875cdfa5f70e99949f
Diff against the start snapshot: 
diff --git a/src/superclaude/cli/engine/workspace.py b/src/superclaude/cli/engine/workspace.py
new file mode 100644
index 000000000..02687e1ab
--- /dev/null
+++ b/src/superclaude/cli/engine/workspace.py
@@ -0,0 +1,228 @@
+"""Scan every project of a workspace, one after the other (issue 1561).
+
+``run_workspace`` finds the ready checkouts under a workspace (``discover.discover``) and calls the
+existing ``worker.run_tick`` once for each. It changes neither ``run_tick`` nor the tick lock: each
+project keeps its own ``tick.lock``, its state folder ``engine/<sha256(resolved root)>/`` and its
+reports in ``<root>/.dev/sweeps``. There is no lock for the workspace as a whole, and the only file
+keyed by the workspace is the small ``engine/workspace-<sha256>.json`` that keeps the stderr log quiet.
+
+One invocation shares the ``TICK_BUDGET_S - TICK_OVERHEAD_S`` seconds of one cron tick: the clock
+starts before discovery, and each project gets ``min(100, remaining - 35)`` seconds as its
+``term_after_s`` (the sweep timeout, plus 30 s of overhead and the 5 s kill grace). A project that
+would get under 20 s, and every later one, is ``deferred`` to the next tick. The one that went
+longest ago without a complete scan goes first, so a deferred project is not starved. Like every
+engine file it imports nothing from ``superclaude.cli.sweep`` or ``superclaude.cli.asks``.
+"""
+
+from __future__ import annotations
+
+import json
+import sys
+import time
+from collections.abc import Callable
+from dataclasses import dataclass
+from datetime import datetime
+from pathlib import Path
+from typing import Any
+
+from .clock import iso_utc, parse_time, utc_now
+from .contract import ModuleSpec
+from .discover import ExcludeUnreadable, NoWorkspace, discover
+from .registry import TICK_BUDGET_S, TICK_OVERHEAD_S
+from .state import (
+    module_state_path,
+    private_umask,
+    read_module_state,
+    root_key,
+    state_base,
+    write_atomic,
+)
+from .worker import run_tick
+
+SWEEP_TERM_S = 100.0  # most one project may take: the sweep module's own timeout
+PROJECT_OVERHEAD_S = 35.0  # 30 s for state writes and the controller, 5 s of kill grace
+MIN_TERM_S = 20.0  # a project is not started with less than this
+LOG_EVERY_S = 3600.0  # while there are projects, say so at least this often
+ORDER_MODULE = "sweep"  # the module whose record says when a project was last scanned
+
+# ``status`` of the whole run, then of one project
+NO_WORKSPACE = "no_workspace"
+EXCLUDE_UNREADABLE = "exclude_unreadable"
+NO_PROJECT = "no_project"
+RAN = "ran"
+DEFERRED = "deferred"
+CONTROLLER_FAILED = "controller_failed"
+
+
+@dataclass(frozen=True)
+class ProjectResult:
+    """What one project's tick did: a ``TickResult`` status, or ``controller_failed`` (``error`` = class name)."""
+
+    root: str
+    status: str
+    modules: tuple[dict[str, Any], ...] = ()
+    error: str | None = None
+
+
+@dataclass(frozen=True)
+class WorkspaceResult:
+    """What one invocation did. ``failed`` is the exit-1 flag; ``deferred`` lists roots left for the next tick."""
+
+    status: str
+    workspace: str
+    candidates: int = 0
+    projects: tuple[ProjectResult, ...] = ()
+    deferred: tuple[str, ...] = ()
+    failed: bool = False
+
+
+def _stderr(line: str) -> None:
+    print(line, file=sys.stderr)  # looked up at call time, so a test can capture it
+
+
+def _last_scan(root: Path, state_home: Path) -> str:
+    """The ``last_complete_scan_at`` of the project's sweep record; ``""`` when there is none (it sorts first)."""
+    record, _problem = read_module_state(
+        module_state_path(root_key(root), ORDER_MODULE, state_home)
+    )
+    return (record.last_complete_scan_at if record else None) or ""
+
+
+def _memory_path(workspace: Path, state_home: Path) -> Path:
+    return (
+        state_home / "superclaude" / "engine" / f"workspace-{root_key(workspace)}.json"
+    )
+
+
+def _remembered(path: Path) -> dict[str, Any] | None:
+    try:
+        data = json.loads(path.read_text(encoding="utf-8"))
+    except (OSError, ValueError):
+        return None
+    return data if isinstance(data, dict) else None
+
+
+def _note_discovery(
+    workspace: Path,
+    roots: list[str],
+    orca_states: list[str],
+    state_home: Path,
+    now: datetime,
+    log: Callable[[str], None],
+) -> None:
+    """Log one line when the set of projects or the Orca state changed, or an hour passed; remember it.
+
+    The memory file is written only when there are projects or the file exists, so a workspace that
+    has always been empty leaves nothing behind. An Orca state of ``missing`` is silent: it keeps the
+    remembered one. The first ``ok`` or ``failed`` after a run with no Orca is remembered without a
+    line, so the next change between the two is a change.
+    """
+    path = _memory_path(workspace, state_home)
+    prior = _remembered(path)
+    seen = [s for s in orca_states if s in ("ok", "failed")]
+    old_orca = (prior or {}).get("orca")
+    orca = seen[-1] if seen else old_orca
+    reasons = []
+    if roots != (prior or {}).get("roots", []):
+        reasons.append("set_changed")
+    if old_orca in ("ok", "failed") and orca in ("ok", "failed") and orca != old_orca:
+        reasons.append("orca_" + orca)
+    if roots and not reasons:
+        logged = parse_time((prior or {}).get("logged_at") or "")
+        if logged is None or (now - logged).total_seconds() >= LOG_EVERY_S:
+            reasons.append("hourly")
+    if not reasons and orca == old_orca:
+        return
+    if reasons:
+        log(
+            f"[engine workspace] projects={len(roots)} orca={orca or 'none'} "
+            f"reason={','.join(reasons)}"
+        )
+    if roots or prior is not None:
+        with private_umask():
+            write_atomic(
+                path,
+                {
+                    "schema_version": 1,
+                    "roots": roots,
+                    "orca": orca,
+                    "logged_at": iso_utc(now)
+                    if reasons
+                    else (prior or {}).get("logged_at"),
+                },
+            )
+
+
+def run_workspace(
+    workspace: str | Path,
+    *,
+    only: str | None,
+    specs: list[ModuleSpec] | None,
+    refs: list[str] | None,
+    state_home: str | Path | None = None,
+    now: Callable[[], datetime] = utc_now,
+    clock: Callable[[], float] = time.monotonic,
+    runner: Callable[..., Any] = run_tick,
+    find: Callable[..., list[Path]] = discover,
+    log: Callable[[str], None] | None = None,
+) -> WorkspaceResult:
+    """Tick every ready project of ``workspace`` once, least recently scanned first.
+
+    Returns before any ``run_tick``, lock, state folder or report exists when the workspace is
+    missing (``no_workspace``), the exclude file cannot be read (``exclude_unreadable``, failed) or no
+    project is ready (``no_project``). A project whose tick raises is ``controller_failed`` and the loop
+    goes on; a project that is busy is ``skipped_overlap`` and the next one starts at once.
+    """
+    started = clock()
+    log = log or _stderr
+    where = str(workspace)
+    home = state_base(state_home)
+    orca_states: list[str] = []
+    try:
+        found = find(workspace, on_orca=orca_states.append)
+    except NoWorkspace:
+        return WorkspaceResult(NO_WORKSPACE, where)
+    except ExcludeUnreadable:
+        return WorkspaceResult(EXCLUDE_UNREADABLE, where, failed=True)
+    roots = sorted(str(p) for p in found)
+    _note_discovery(Path(workspace).resolve(), roots, orca_states, home, now(), log)
+    if not found:
+        return WorkspaceResult(NO_PROJECT, where)
+
+    # a record with no complete scan sorts as "" and so goes first; ties by path
+    order = sorted(found, key=lambda p: (_last_scan(p, home), str(p)))
+    usable = TICK_BUDGET_S - TICK_OVERHEAD_S
+    projects: list[ProjectResult] = []
+    deferred: list[str] = []
+    failed = False
+    for root in order:
+        term = min(SWEEP_TERM_S, usable - (clock() - started) - PROJECT_OVERHEAD_S)
+        if deferred or term < MIN_TERM_S:  # once one is deferred, so is every later one
+            deferred.append(str(root))
+            continue
+        try:
+            tick = runner(
+                root,
+                specs=specs,
+                refs=refs,
+                only=only,
+                state_home=state_home,
+                now=now,
+                term_after_s=term,
+            )
+        except (
+            Exception
+        ) as exc:  # one project's controller failure never stops the others
+            projects.append(
+                ProjectResult(str(root), CONTROLLER_FAILED, error=type(exc).__name__)
+            )
+            failed = True
+            continue
+        projects.append(ProjectResult(str(root), tick.status, tuple(tick.modules)))
+        if (
+            tick.status == "ran"
+        ):  # only now is it known that a scan started (``plan_tick`` decides inside)
+            log(f"[engine workspace] ran project={root}")
+    return WorkspaceResult(
+        RAN, where, len(found), tuple(projects), tuple(deferred), failed
+    )
diff --git a/tests/engine/fake_modules.py b/tests/engine/fake_modules.py
index 1d68d4026..8ea056089 100644
--- a/tests/engine/fake_modules.py
+++ b/tests/engine/fake_modules.py
@@ -41,6 +41,7 @@ BEHAVIORS = (
     "runs",
     "runs_control",
     "orca_where",
+    "reports",
 )
 HANG_S = 600.0
 CASE_ENV = "SC1330_CASE"  # the test names the case of the `runs` behavior here
@@ -141,6 +142,10 @@ class Fake:
             (Path(ctx.state_dir) / "orca_where.json").write_text(
                 json.dumps({"returncode": code, "cwd": os.getcwd()})
             )
+        elif b == "reports":  # what the real sweep does: one report folder in its own checkout (issue 1561)
+            report = Path(ctx.root) / ".dev" / "sweeps" / "latest.json"
+            report.parent.mkdir(parents=True, exist_ok=True)
+            report.write_text(json.dumps({"root": str(ctx.root)}))
         elif b == "caps":
             seen = {
                 "wanted": 100.0,
diff --git a/tests/engine/test_workspace.py b/tests/engine/test_workspace.py
new file mode 100644
index 000000000..e935820cc
--- /dev/null
+++ b/tests/engine/test_workspace.py
@@ -0,0 +1,477 @@
+"""``run_workspace``: one tick per project of a workspace (issue 1561, task 4).
+
+Most tests inject the runner, the finder and the clocks; the overlap and per-project-folder tests run the
+real ``run_tick`` through ``fake_modules``. No test starts Orca: the ``ws`` fixture points
+``ORCA_CLI_COMMAND`` at a missing file.
+"""
+
+from __future__ import annotations
+
+import json
+from datetime import datetime, timedelta, timezone
+from pathlib import Path
+
+import pytest
+
+from superclaude.cli.engine import workspace as wsmod
+from superclaude.cli.engine.registry import TICK_BUDGET_S, TICK_OVERHEAD_S
+from superclaude.cli.engine.schedule import tick_lock
+from superclaude.cli.engine.state import (
+    ModuleState,
+    module_state_path,
+    root_key,
+    write_module_state,
+)
+from superclaude.cli.engine.worker import TickResult, UntrustedCwd, run_tick
+from superclaude.cli.engine.workspace import run_workspace
+
+from .fake_modules import spec_for
+from .test_worker import ENV, trusted_root_or_skip
+
+SHA = "0123456789abcdef0123456789abcdef01234567"
+T0 = datetime(2026, 12, 20, 12, 0, tzinfo=timezone.utc)
+LONG_AGO = "2026-01-01T00:00:00Z"
+
+
+@pytest.fixture
+def ws(tmp_path, monkeypatch):
+    """A workspace folder, an empty state home and a home with no exclude file."""
+    xdg = tmp_path / "xdg"
+    xdg.mkdir()
+    monkeypatch.setenv("XDG_STATE_HOME", str(xdg))
+    monkeypatch.setenv("HOME", str(tmp_path / "home"))
+    monkeypatch.setenv("ORCA_CLI_COMMAND", str(tmp_path / "no-orca"))
+    root = tmp_path / "workspaces"
+    root.mkdir()
+    return root
+
+
+@pytest.fixture(autouse=True)
+def no_user_site(monkeypatch):
+    import site
+
+    monkeypatch.setattr(site, "ENABLE_USER_SITE", False)
+
+
+def make_checkout(parent: Path, name: str) -> Path:
+    folder = parent / name
+    (folder / ".git").mkdir(parents=True)
+    (folder / ".git" / "HEAD").write_text(SHA + "\n", encoding="utf-8")
+    return folder
+
+
+def snapshot(folder: Path) -> dict[str, bytes | None]:
+    return {
+        str(p.relative_to(folder)): (p.read_bytes() if p.is_file() else None)
+        for p in sorted(folder.rglob("*"))
+    }
+
+
+def put_record(home: Path, root: Path, last: str | None, status="success") -> None:
+    key = root_key(root.resolve())
+    write_module_state(
+        module_state_path(key, "sweep", home),
+        ModuleState(
+            module_id="sweep",
+            root_key=key,
+            attempt_id="t",
+            started_at=LONG_AGO,
+            cycle_started_at=LONG_AGO,
+            status=status,
+            finished_at=LONG_AGO,
+            last_complete_scan_at=last,
+        ),
+    )
+
+
+class Clock:
+    def __init__(self) -> None:
+        self.t = 0.0
+
+    def __call__(self) -> float:
+        return self.t
+
+
+class Runner:
+    """Records each call as ``(folder name, term_after_s)``; ``cost`` moves the fake clock, ``status`` is the answer."""
+
+    def __init__(self, clock=None, cost=None, status=None, raises=None) -> None:
+        self.clock, self.cost = clock, cost or {}
+        self.status, self.raises = status or {}, raises or {}
+        self.calls: list[tuple[str, float]] = []
+
+    def __call__(self, root, **kw):
+        name = Path(root).name
+        self.calls.append((name, kw.get("term_after_s")))
+        if self.clock is not None:
+            self.clock.t += self.cost.get(name, 0.0)
+        if name in self.raises:
+            raise self.raises[name]
+        return TickResult(self.status.get(name, "nothing_due"))
+
+    @property
+    def names(self) -> list[str]:
+        return [n for n, _ in self.calls]
+
+
+class Finder:
+    """A stand-in for ``discover``: fixed roots, an optional Orca state, an optional clock step."""
+
+    def __init__(self, roots, orca=None, clock=None, spend=0.0) -> None:
+        self.roots, self.orca = roots, orca
+        self.clock, self.spend = clock, spend
+
+    def __call__(self, workspace, on_orca=None):
+        if self.clock is not None:
+            self.clock.t += self.spend
+        if self.orca and on_orca:
+            on_orca(self.orca)
+        return list(self.roots)
+
+
+def run(ws, runner, **kw):
+    kw.setdefault("only", None)
+    kw.setdefault("specs", None)
+    kw.setdefault("refs", None)
+    kw.setdefault("state_home", ws.parent / "xdg")
+    return run_workspace(ws, runner=runner, **kw)
+
+
+def never(*args, **kw):
+    raise AssertionError("run_tick must not be called")
+
+
+# --- nothing to scan ---------------------------------------------------------------------------
+
+
+def test_zero_projects_and_a_missing_or_symlinked_workspace_touch_nothing(
+    ws, tmp_path, capsys
+):
+    outside = tmp_path / "outside"
+    make_checkout(outside, "real")
+    link = tmp_path / "link"
+    link.symlink_to(outside, target_is_directory=True)
+    xdg = tmp_path / "xdg"
+    before = snapshot(tmp_path)
+    cases = [
+        (ws, wsmod.NO_PROJECT),  # an empty folder
+        (tmp_path / "missing", wsmod.NO_WORKSPACE),
+        (link, wsmod.NO_WORKSPACE),  # a symlink, though a checkout lies behind it
+    ]
+    for workspace, status in cases:
+        result = run_workspace(
+            workspace,
+            only=None,
+            specs=None,
+            refs=None,
+            state_home=xdg,
+            runner=never,
+        )
+        assert result.status == status
+        assert result.failed is False
+        assert result.projects == () and result.deferred == ()
+    assert (
+        snapshot(tmp_path) == before
+    )  # not a state folder, lock, report or memory file
+    assert capsys.readouterr().err == ""
+
+
+def test_an_unreadable_exclude_file_scans_nothing_and_fails(ws, tmp_path, capsys):
+    (tmp_path / "home" / ".aidev" / "engine-exclude").mkdir(
+        parents=True
+    )  # a folder, not a file
+    make_checkout(ws, "a")
+    before = snapshot(tmp_path)
+    result = run(ws, never)
+    assert result.status == wsmod.EXCLUDE_UNREADABLE and result.failed is True
+    assert snapshot(tmp_path) == before
+    assert capsys.readouterr().err == ""
+
+
+# --- order and budget --------------------------------------------------------------------------
+
+
+def test_projects_with_no_complete_scan_go_first_then_the_oldest(ws, tmp_path):
+    xdg = tmp_path / "xdg"
+    folders = {n: make_checkout(ws, n) for n in "abcd"}
+    put_record(xdg, folders["a"], "2026-01-02T00:00:00Z")
+    put_record(xdg, folders["b"], "2026-01-01T00:00:00Z")
+    put_record(
+        xdg, folders["d"], None, status="failed"
+    )  # a record, but no complete scan (M10)
+    runner = Runner()
+    result = run(ws, runner)
+    assert runner.names == ["c", "d", "b", "a"]
+    assert result.candidates == 4 and result.failed is False
+
+
+def test_the_budget_is_shared_and_a_project_is_not_started_with_under_20_seconds(ws):
+    for n in "abc":
+        make_checkout(ws, n)
+    clock = Clock()
+    runner = Runner(clock, cost={"a": 100.0, "b": 75.0})
+    result = run(ws, runner, clock=clock)
+    usable = TICK_BUDGET_S - TICK_OVERHEAD_S
+    assert usable == 210.0
+    assert runner.calls == [
+        ("a", 100.0),
+        ("b", 75.0),
+    ]  # 210 - 100 - 35, then 100 s of cap
+    assert [Path(r).name for r in result.deferred] == ["c"]
+    assert [Path(p.root).name for p in result.projects] == ["a", "b"]
+
+
+@pytest.mark.parametrize(
+    ("spent", "started"),
+    [(155.0, True), (155.5, False), (180.0, False)],  # 210 - spent - 35 against 20
+)
+def test_a_slow_discovery_spends_part_of_the_budget(ws, spent, started):
+    a = make_checkout(ws, "a")
+    clock = Clock()
+    runner = Runner(clock)
+    result = run(ws, runner, clock=clock, find=Finder([a], clock=clock, spend=spent))
+    if started:
+        assert runner.calls == [("a", 20.0)]
+        assert result.deferred == ()
+    else:
+        assert runner.calls == []  # no run_tick for a project that would get under 20 s
+        assert [Path(r).name for r in result.deferred] == ["a"]
+
+
+def test_a_project_that_uses_most_of_the_budget_defers_every_later_one(ws):
+    for n in "abc":
+        make_checkout(ws, n)
+    clock = Clock()
+    runner = Runner(clock, cost={"a": 180.0})
+    result = run(ws, runner, clock=clock)
+    assert runner.names == ["a"]
+    assert [Path(r).name for r in result.deferred] == ["b", "c"]
+
+
+# --- exclusion, failure and overlap ------------------------------------------------------------
+
+
+def test_an_excluded_clone_is_never_ticked(ws, tmp_path):
+    make_checkout(ws, "a")
+    b = make_checkout(ws, "b")
+    exclude = tmp_path / "home" / ".aidev" / "engine-exclude"
+    exclude.parent.mkdir(parents=True)
+    exclude.write_text(f"{b.resolve()}\n", encoding="utf-8")
+    runner = Runner()
+    result = run(ws, runner)
+    assert runner.names == ["a"] and result.candidates == 1
+
+
+def test_a_project_whose_tick_raises_is_reported_and_the_others_still_run(ws):
+    for n in "abc":
+        make_checkout(ws, n)
+    runner = Runner(raises={"b": UntrustedCwd("root_holds_cwd")})
+    result = run(ws, runner)
+    assert runner.names == ["a", "b", "c"]
+    by = {Path(p.root).name: p for p in result.projects}
+    assert by["b"].status == wsmod.CONTROLLER_FAILED and by["b"].error == "UntrustedCwd"
+    assert by["a"].status == "nothing_due" and by["c"].status == "nothing_due"
+    assert result.failed is True
+
+
+def test_a_busy_project_is_skipped_and_the_next_one_starts(ws, tmp_path):
+    trusted_root_or_skip()
+    xdg = tmp_path / "xdg"
+    a = make_checkout(ws, "a")
+    outside = tmp_path / "outside"
+    b = make_checkout(outside, "b")
+    (ws / "link").symlink_to(
+        b, target_is_directory=True
+    )  # b is reached through a symlinked child
+
+    def real(root, **kw):
+        return run_tick(root, env=ENV, **kw)
+
+    with tick_lock(root_key(b.resolve()), xdg):  # the key of the resolved folder
+        result = run(
+            ws,
+            real,
+            specs=[spec_for("reports")],
+            refs=["fake_modules:S_reports"],
+        )
+    by = {p.root: p.status for p in result.projects}
+    assert by == {str(a.resolve()): "ran", str(b.resolve()): "skipped_overlap"}
+    assert result.failed is False
+
+
+def test_each_project_keeps_its_own_state_and_report_folders(ws, tmp_path):
+    trusted_root_or_skip()
+    xdg = tmp_path / "xdg"
+    folders = [make_checkout(ws, n) for n in "ab"]
+
+    def real(root, **kw):
+        return run_tick(root, env=ENV, **kw)
+
+    result = run(ws, real, specs=[spec_for("reports")], refs=["fake_modules:S_reports"])
+    assert [p.status for p in result.projects] == ["ran", "ran"]
+    keys = {root_key(f.resolve()) for f in folders}
+    assert len(keys) == 2
+    engine = xdg / "superclaude" / "engine"
+    assert sorted(p.name for p in engine.iterdir()) == sorted(
+        [*keys, f"workspace-{root_key(ws.resolve())}.json"]
+    )
+    for f in folders:
+        assert (engine / root_key(f.resolve()) / "fake" / "state.json").is_file()
+        report = json.loads((f / ".dev" / "sweeps" / "latest.json").read_text())
+        assert report == {
+            "root": str(f.resolve())
+        }  # each report names its own checkout
+    assert not (ws / ".dev").exists()  # nothing at workspace level
+
+
+# --- the quiet log -----------------------------------------------------------------------------
+
+
+def memory(ws: Path) -> Path:
+    return (
+        ws.parent
+        / "xdg"
+        / "superclaude"
+        / "engine"
+        / f"workspace-{root_key(ws.resolve())}.json"
+    )
+
+
+def test_an_unchanged_set_and_orca_state_write_no_line_and_no_file_change(ws):
+    roots = [make_checkout(ws, "a"), make_checkout(ws, "b")]
+    lines: list[str] = []
+    finder = Finder(roots, orca="ok")
+    run(ws, Runner(), find=finder, log=lines.append, now=lambda: T0)
+    assert len(lines) == 1 and "set_changed" in lines[0]
+    first = (memory(ws).read_bytes(), memory(ws).stat().st_mtime_ns)
+    lines.clear()
+    run(
+        ws,
+        Runner(),
+        find=finder,
+        log=lines.append,
+        now=lambda: T0 + timedelta(seconds=3599),
+    )
+    assert lines == []
+    assert (memory(ws).read_bytes(), memory(ws).stat().st_mtime_ns) == first
+
+
+def test_a_new_clone_writes_exactly_one_line(ws):
+    a, b = make_checkout(ws, "a"), make_checkout(ws, "b")
+    lines: list[str] = []
+    run(ws, Runner(), find=Finder([a]), log=lines.append, now=lambda: T0)
+    lines.clear()
+    run(ws, Runner(), find=Finder([a, b]), log=lines.append, now=lambda: T0)
+    assert len(lines) == 1 and "projects=2" in lines[0]
+
+
+def test_a_project_that_ran_writes_one_line_only_when_its_tick_returns_ran(ws):
+    a, b = make_checkout(ws, "a"), make_checkout(ws, "b")
+    finder = Finder([a, b])
+    lines: list[str] = []
+    run(ws, Runner(), find=finder, log=lines.append, now=lambda: T0)
+    lines.clear()
+    run(ws, Runner(status={"b": "ran"}), find=finder, log=lines.append, now=lambda: T0)
+    assert len(lines) == 1 and str(b.resolve()) in lines[0]
+    lines.clear()
+    run(
+        ws,
+        Runner(status={"a": "skipped_overlap"}),
+        find=finder,
+        log=lines.append,
+        now=lambda: T0,
+    )
+    assert lines == []  # a skipped or idle project says nothing
+
+
+def test_orca_failing_after_ok_writes_one_line_and_missing_is_silent(ws):
+    a = make_checkout(ws, "a")
+    lines: list[str] = []
+
+    def go(orca):
+        lines.clear()
+        run(ws, Runner(), find=Finder([a], orca=orca), log=lines.append, now=lambda: T0)
+
+    go("ok")
+    assert len(lines) == 1
+    go("ok")
+    assert lines == []
+    go("failed")
+    assert len(lines) == 1 and "orca_failed" in lines[0]
+    go("failed")
+    assert lines == []
+    go("missing")  # no Orca at all keeps the remembered state
+    assert lines == []
+
+
+def test_the_first_ok_after_a_run_with_no_orca_is_remembered_without_a_line(ws):
+    a = make_checkout(ws, "a")
+    lines: list[str] = []
+
+    def go(orca):
+        lines.clear()
+        run(
+            ws,
+            Runner(),
+            find=Finder([a], orca=orca),
+            log=lines.append,
+            now=lambda: T0,
+        )
+
+    go("missing")  # the first run: one line for the new set, no Orca state remembered
+    assert len(lines) == 1
+    go("ok")  # remembered, but it is not a change between ok and failed
+    assert lines == []
+    go("failed")
+    assert len(lines) == 1 and "orca_failed" in lines[0]
+
+
+def test_a_line_comes_once_an_hour_while_there_are_projects(ws):
+    a = make_checkout(ws, "a")
+    lines: list[str] = []
+    finder = Finder([a])
+    run(ws, Runner(), find=finder, log=lines.append, now=lambda: T0)
+    lines.clear()
+    later = T0 + timedelta(seconds=3600)
+    run(ws, Runner(), find=finder, log=lines.append, now=lambda: later)
+    assert len(lines) == 1 and "hourly" in lines[0]
+    lines.clear()
+    run(
+        ws,
+        Runner(),
+        find=finder,
+        log=lines.append,
+        now=lambda: later + timedelta(seconds=60),
+    )
+    assert lines == []
+
+
+def test_a_workspace_that_empties_is_logged_once_and_then_stays_quiet(ws):
+    a = make_checkout(ws, "a")
+    lines: list[str] = []
+    run(ws, Runner(), find=Finder([a]), log=lines.append, now=lambda: T0)
+    lines.clear()
+    result = run(ws, never, find=Finder([]), log=lines.append, now=lambda: T0)
+    assert result.status == wsmod.NO_PROJECT
+    assert len(lines) == 1 and "projects=0" in lines[0]
+    lines.clear()
+    run(
+        ws,
+        never,
+        find=Finder([]),
+        log=lines.append,
+        now=lambda: T0 + timedelta(hours=5),
+    )
+    assert lines == []
+
+
+def test_a_workspace_that_was_always_empty_leaves_no_memory_file(ws):
+    run(ws, never, find=Finder([]), log=lambda line: None, now=lambda: T0)
+    assert not memory(ws).exists()
+
+
+def test_the_default_log_goes_to_stderr(ws, capsys):
+    make_checkout(ws, "a")
+    run(ws, Runner())
+    err = capsys.readouterr().err
+    assert err.count("[engine workspace]") == 1

Codegraph context
index_state: fresh
access: mcp
checked_at: 2026-12-20T20:21:04Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1561
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1561
call codegraph only when index_state: fresh, never to widen scope
Dependents of the changed behaviour not in the diff (Grep floor): workspace.py is new and has no caller yet (Task 5 adds the CLI call). It calls worker.run_tick, discover.discover, state.read_module_state, state.module_state_path, state.root_key, state.state_base, state.write_atomic, state.private_umask and registry.TICK_BUDGET_S and TICK_OVERHEAD_S, none of which the diff changes. tests/engine/test_import_boundaries.py and tests/engine/test_callsite_inventory.py scan every engine file, and both pass with the new file. tests/engine/fake_modules.py gains one behavior, reports, which only the new test selects (BEHAVIORS is used nowhere else).

Delta diff from the previous reviewed tree (empty on the first review): diff --git a/src/superclaude/cli/engine/workspace.py b/src/superclaude/cli/engine/workspace.py
index b4191b69d..02687e1ab 100644
--- a/src/superclaude/cli/engine/workspace.py
+++ b/src/superclaude/cli/engine/workspace.py
@@ -112,30 +112,32 @@ def _note_discovery(
 ) -> None:
     """Log one line when the set of projects or the Orca state changed, or an hour passed; remember it.
 
-    The memory file is written only with a line, and only when there are projects or the file exists,
-    so a workspace that has always been empty leaves nothing behind. An Orca state of ``missing`` is
-    silent: it keeps the remembered one.
+    The memory file is written only when there are projects or the file exists, so a workspace that
+    has always been empty leaves nothing behind. An Orca state of ``missing`` is silent: it keeps the
+    remembered one. The first ``ok`` or ``failed`` after a run with no Orca is remembered without a
+    line, so the next change between the two is a change.
     """
     path = _memory_path(workspace, state_home)
     prior = _remembered(path)
     seen = [s for s in orca_states if s in ("ok", "failed")]
-    orca = seen[-1] if seen else (prior or {}).get("orca")
+    old_orca = (prior or {}).get("orca")
+    orca = seen[-1] if seen else old_orca
     reasons = []
     if roots != (prior or {}).get("roots", []):
         reasons.append("set_changed")
-    old_orca = (prior or {}).get("orca")
     if old_orca in ("ok", "failed") and orca in ("ok", "failed") and orca != old_orca:
         reasons.append("orca_" + orca)
     if roots and not reasons:
         logged = parse_time((prior or {}).get("logged_at") or "")
         if logged is None or (now - logged).total_seconds() >= LOG_EVERY_S:
             reasons.append("hourly")
-    if not reasons:
+    if not reasons and orca == old_orca:
         return
-    log(
-        f"[engine workspace] projects={len(roots)} orca={orca or 'none'} "
-        f"reason={','.join(reasons)}"
-    )
+    if reasons:
+        log(
+            f"[engine workspace] projects={len(roots)} orca={orca or 'none'} "
+            f"reason={','.join(reasons)}"
+        )
     if roots or prior is not None:
         with private_umask():
             write_atomic(
@@ -144,7 +146,9 @@ def _note_discovery(
                     "schema_version": 1,
                     "roots": roots,
                     "orca": orca,
-                    "logged_at": iso_utc(now),
+                    "logged_at": iso_utc(now)
+                    if reasons
+                    else (prior or {}).get("logged_at"),
                 },
             )
 
diff --git a/tests/engine/test_workspace.py b/tests/engine/test_workspace.py
index e0d963512..e935820cc 100644
--- a/tests/engine/test_workspace.py
+++ b/tests/engine/test_workspace.py
@@ -404,6 +404,28 @@ def test_orca_failing_after_ok_writes_one_line_and_missing_is_silent(ws):
     assert lines == []
 
 
+def test_the_first_ok_after_a_run_with_no_orca_is_remembered_without_a_line(ws):
+    a = make_checkout(ws, "a")
+    lines: list[str] = []
+
+    def go(orca):
+        lines.clear()
+        run(
+            ws,
+            Runner(),
+            find=Finder([a], orca=orca),
+            log=lines.append,
+            now=lambda: T0,
+        )
+
+    go("missing")  # the first run: one line for the new set, no Orca state remembered
+    assert len(lines) == 1
+    go("ok")  # remembered, but it is not a change between ok and failed
+    assert lines == []
+    go("failed")
+    assert len(lines) == 1 and "orca_failed" in lines[0]
+
+
 def test_a_line_comes_once_an_hour_while_there_are_projects(ws):
     a = make_checkout(ws, "a")
     lines: list[str] = []
Earlier blocking findings of this start (empty on the first review): F1.1 (blocking, B4, T4.AC7, family quiet-log-orca-memory) at=src/superclaude/cli/engine/workspace.py:126-133: the Orca state is stored only when some other reason fires, so ok then failed is missed after a first run with Orca missing. The fix remembers the latest seen ok or failed state when it differs from the stored one, even without another reason, and writes the file in that case.
Saved-probe re-check hit locations (may be empty): Probe probe-1-1 (family quiet-log-orca-memory), command: grep -n -E 'old_o.ca|o.ca_states|"o.ca"' src/superclaude/cli/engine/workspace.py
hits now: workspace.py:108, 122, 123, 124, 128, 134, 148, 180, 182, 188
coupled sites to re-check: the early return at workspace.py:134, the write condition near workspace.py:140 and the docstring of _note_discovery (workspace.py:113-119)

Do not trust the implementer's report.

First mark each earlier blocking finding resolved, open or regressed from the diff. Then, for each AC, mark it met or unmet. Require citations: every AC you mark, met or unmet, carries a `path:line` or `Ti.ACk@path:line` citation, and an unmet mark lists the finding ids behind it. Do not return a verdict; the orchestrator computes it.

For every finding answer four questions, each yes or no:
1. ac-outcome-missing: is output an AC requires absent, or does it contradict the AC text, or does an evidence claim you could not verify have no evidence row?
2. false-claim: is a claim in delivered text or code false against live source, or does a recipe or instruction followed as written not do what the text says?
3. harmful-effect: does code or a recipe this task added or changed write, append, chmod or delete tracked or production data, mutate state outside the task's declared outputs, or expose a secret?
4. quoted-constraint-breach: does the diff violate a quoted plan constraint, out-of-scope, non-goal or non-negotiable item, or an explicit task instruction?

Anchor rule: cite exactly one anchor per yes. ac-outcome-missing: the quoted AC words. false-claim: the live-source path:line holding the contradicting text. harmful-effect: the diff line that is the write. quoted-constraint-breach: the quoted constraint or instruction text. A yes without a valid anchor does not block.

Write one line per finding:
F<k>.<j> ac=<Ti.ACk|scope> at=<path:line> anchor=<quoted text or path:line> chk=<amiss,false,harm,constraint as y/n> family=<id> fix=<text> [covers=<quoted AC clause or constraint>]: <text>
Do not write sev=, trigger=, first= or origin=; the orchestrator adds them. Write one status line per earlier blocking finding: F<m>.<j> resolved|open|regressed.

Inside /sc:implement this protocol's severity model governs this review and takes precedence over the session's output style and the copy of it injected into every subagent; only blocking findings may fail an attempt.

You are not given an adviser answer, brief, evidence file or troubleshoot report. Do not read the retry folders (legacy `.dev/implement/<slug>/retries/`, managed `<pkg>/artifacts/retries/`) or `.dev/troubleshoot/`. A citation into either makes the verdict `cannot-verify`.
The prior-findings slot above carries earlier blocking finding lines that the orchestrator copies byte for byte from `review-*.md` and `repair-*.md`; they reach you as prompt text, not as an evidence file. Do not read those folders to get them, and never cite the slot or the file it came from.
