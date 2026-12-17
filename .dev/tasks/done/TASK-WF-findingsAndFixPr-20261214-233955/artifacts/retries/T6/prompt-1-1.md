d40e3abdd69cbb2894facd899baea465b62947df
Review one task for spec compliance.

Task brief: ## Task 6: Add the coordinator-Run lookup to the watcher and register its call sites

Depends on: Task 4, Task 5

Add `src/superclaude/cli/coord_watch/target.py` with `find_coordinator_run(ctx)`, returning a `Discovery` (`found`, `missing`, `ambiguous` or `unreadable`) from `superclaude.cli.asks.relay`. It: returns `unreadable` ("not enough time left") when `call_timeout(ctx, ORCA_TIMEOUT_SECONDS)` is below the Orca timeout, as `send_wake` in `src/superclaude/cli/coord_watch/send.py` does, so a tick with under 30 s left ends `run_mismatch` with the lookup message "not enough time left", no send and no state change (F-03); reads the repo name by running `git -C <ctx.root> remote get-url origin` through `subprocess.run` with no shell, a 10 s timeout, `check=False`, and the argv checked against `WATCH_READ_GIT` first, then `repo_name_from_origin`; reads the Runs through `read_runner(["orchestration", "run-list", "--json"])`; and returns `project_run_from_reply(code, out, name)`. `OSError` other than `ArgvRejected`, `subprocess.SubprocessError` and an unusable origin become `unreadable` with a message naming the cause; `ArgvRejected` is re-raised, as in `send_wake` (a bug here, never retried). It never creates or binds a Run and starts nothing else.

Acceptance criteria:
- New `tests/coord_watch/test_target.py` (patch `orca.orca_runner` and `subprocess.run` as `tests/engine/test_callsite_inventory.py` does): found with 5 Runs in the scan; found when the coordinator Run is not among them; missing; ambiguous; `COORD-IronClaude-tools`; another project's `COORD-IronOrca` Run; a malformed Run row; unreadable `run-list` (nonzero exit, not JSON, timeout); unreadable origin (git failure, not a GitHub URL, timeout); not enough time left starts no process; the argv it runs is exactly `["git", "-C", str(root), "remote", "get-url", "origin"]` and `["orchestration", "run-list", "--json"]`.
- `tests/engine/test_callsite_inventory.py` is updated on purpose: `POLICIES` gains `watch_read` and `watch_git`; `CALLS` gains `("coord_watch/target.py", "find_coordinator_run", "read_runner", 1): "watch_read"` and the `subprocess.run` site as `"watch_git"` (with the same drop-the-leading-`git` handling that `"git"` has in `problems()`); a new real-caller test shows the lookup's argvs fit the two policies, and the existing self-test that a path outside the table fails still passes.
- `tests/engine/test_callsite_static.py` is updated on purpose: the watcher literals fit the send policy or the two read policies, the count in `test_every_watcher_literal_argv_fits_the_wake_policy` becomes the real number of argv literals, and `test_the_git_call_is_seen_here_and_is_the_only_one` expects the `relay.py` git call and the `target.py` git call, nothing else.
- `uv run pytest tests/coord_watch tests/engine tests/asks -q` passes. Mutation check: let the lookup return the first Run it sees and the "two Runs" and "other project" tests fail.
Global constraints: 
- Keep the 90 s sweep budget and its pins unchanged: `Budget` in `src/superclaude/cli/sweep/probes.py`, `tests/sweep/test_probes_allowlist.py` (the two 90 s assertions), and `tests/engine/test_registry_modules.py` (the 190 s sum). Do not touch `QUIET_FINGERPRINT_FIELDS` or `WATCH_CONSUMED_FIELDS` in `src/superclaude/cli/sweep/contract.py`; their pin in `tests/sweep/test_watch_contract.py` stays green.
- The cutoff never drops a ledger entry that has the reason `live_worktree` or `hook_added`. The first is the owner-approved exception for a live worktree. The second is an addition that the source does not state: `add_run` in `src/superclaude/cli/sweep/ledger.py` gives a Run that was just restarted by the hook the reason `hook_added` and a fresh `added_at` but keeps its old `last_active_at`, so without the exception a restarted Run would drop. Report it as a deviation from the source text.
- The age check is the function `entry_recent` in `src/superclaude/cli/sweep/ledger.py`, not `ledger_entry_recent` in `src/superclaude/cli/sweep/scope.py` as the source note names it: `scope.py` imports only the standard library, while the check needs `STALE_TASK_DAYS` and `_as_dt` from `ledger.py` (which imports `click` and the engine modules). Report it as a deviation from the source text, with this reason.
- The source note says `observe()` takes the Run id as an argument. The plan instead leaves the Run out of `observe` and sets it in the module's `process` stage, so the payload checks still run before the Run lookup (an invalid scan stays `input_unusable` whatever the lookup says, as today) and `Observation` keeps its shape for `src/superclaude/cli/coord_watch/pending.py` and `changes.py`. Report it as a deviation from the source text, with this reason.
- A ledger entry with no usable `last_active_at` (a ledger written before this change, or a Run added by hand) is dropped only when its existing flag `stale_open_tasks_only` is true. Worker times (`worker-show`) are not part of "last active".
- The watcher's lookup of the coordinator Run adds exactly two read-only argvs to its allowlist: `orchestration run-list --json` and `git -C <root> remote get-url origin`. Nothing else is added, and the send argv of `WATCH_SEND` is unchanged. Missing, ambiguous and unreadable all end the tick with the existing token `run_mismatch`: no send, no state change.
- Existing pins change only where the design changes on purpose, and only in the files the tasks name. Tests that pin the old exactly-one-Run rule are rewritten, not deleted.
- Out of scope: the cron line, the host, X-006, switching the wake on, the 90 s budget, reading `git status` in parallel, a timing record in the report, and `/usr/local/bin/superclaude`. The documents keep saying that stage two (the wake) is not switched on.
- Use `uv run` for every Python command and `uvx ruff@0.15.20` for lint and format checks (the version CI uses).
Start sha: d40e3abdd69cbb2894facd899baea465b62947df
Diff against the start snapshot: diff --git a/src/superclaude/cli/coord_watch/target.py b/src/superclaude/cli/coord_watch/target.py
new file mode 100644
index 000000000..efa5609f5
--- /dev/null
+++ b/src/superclaude/cli/coord_watch/target.py
@@ -0,0 +1,85 @@
+"""Find the coordinator Run the wake goes to (issue 1347, follow-up).
+
+``find_coordinator_run`` is the one Run whose objective starts with ``COORD-<RepoName>``, found from the
+checkout's ``origin`` remote and ``orchestration run-list --json``: the lookup the ask relay uses, with
+the same matching rules (``asks.relay``), so the number of Runs in the sweep's scope no longer matters.
+It runs two read-only argv, both checked against the watcher's policies before any process starts,
+and it never creates or binds a Run.
+
+Every failure is a ``Discovery`` of kind ``unreadable`` (a missing Run is ``missing``, two or more are
+``ambiguous``); the module ends the tick with ``run_mismatch`` for each, so nothing is sent. The lookup
+starts nothing when the module has less than the 30 s of the Orca call left, and looks at the clock
+again after the git read, so it never leaves the module a send it has no time for.
+"""
+
+from __future__ import annotations
+
+import subprocess
+from pathlib import Path
+
+from superclaude.cli.asks.relay import (
+    Discovery,
+    project_run_from_reply,
+    repo_name_from_origin,
+)
+from superclaude.cli.engine import orca
+from superclaude.cli.engine.allowlist import ArgvRejected, check
+from superclaude.cli.engine.contract import ModuleContext, call_timeout
+
+from .policy import WATCH_READ_GIT, read_runner
+
+GIT_TIMEOUT_S = 10.0
+NO_TIME = "not enough time left"
+
+
+def _unreadable(cause: str) -> Discovery:
+    return Discovery("unreadable", message=cause)
+
+
+def _no_time(ctx: ModuleContext) -> bool:
+    """True when less time is left than the Orca call that follows needs (it cannot be cut short)."""
+    wanted = orca.ORCA_TIMEOUT_SECONDS
+    return call_timeout(ctx, wanted) < wanted
+
+
+def _origin_name(ctx: ModuleContext) -> tuple[str | None, str]:
+    """The repository name of ``origin`` in ``ctx.root``, or ``(None, cause)``."""
+    root = str(Path(ctx.root).absolute())  # the policy takes an absolute path only
+    argv = ["git", "-C", root, "remote", "get-url", "origin"]
+    # ArgvRejected here is a bug: it is never turned into a result
+    check(WATCH_READ_GIT, argv[1:])
+    try:
+        proc = subprocess.run(
+            argv,
+            capture_output=True,
+            text=True,
+            timeout=GIT_TIMEOUT_S,
+            check=False,
+        )
+    except (OSError, subprocess.SubprocessError) as exc:
+        return None, f"git could not read the origin remote ({type(exc).__name__})"
+    if proc.returncode != 0:
+        return None, "git could not read the origin remote"
+    return repo_name_from_origin(proc.stdout)
+
+
+def find_coordinator_run(ctx: ModuleContext) -> Discovery:
+    """The coordinator Run of this checkout: ``found`` with its id, or why none was chosen."""
+    if _no_time(ctx):
+        return _unreadable(NO_TIME)
+    name, cause = _origin_name(ctx)
+    if name is None:
+        return _unreadable(cause)
+    if _no_time(ctx):  # the git read took time: the Orca read must still fit
+        return _unreadable(NO_TIME)
+    try:
+        code, out = read_runner(["orchestration", "run-list", "--json"])
+    except ArgvRejected:
+        raise  # a bug in this file, not a lookup failure
+    except FileNotFoundError:
+        return _unreadable("the Orca CLI was not found")
+    except (OSError, subprocess.SubprocessError) as exc:
+        return _unreadable(
+            f"`orchestration run-list` did not run ({type(exc).__name__})"
+        )
+    return project_run_from_reply(code, out, name)
diff --git a/tests/coord_watch/test_target.py b/tests/coord_watch/test_target.py
new file mode 100644
index 000000000..51cb959fa
--- /dev/null
+++ b/tests/coord_watch/test_target.py
@@ -0,0 +1,223 @@
+"""The coordinator-Run lookup of the watcher (issue 1347, follow-up).
+
+``find_coordinator_run`` reads the origin remote with ``git -C <root> remote get-url origin`` and the
+Runs with ``orchestration run-list --json``. Both are patched here, so no process starts and no
+real Orca is touched.
+"""
+
+from __future__ import annotations
+
+import json
+import subprocess
+import time
+from types import SimpleNamespace
+
+import pytest
+
+from superclaude.cli.coord_watch import target
+from superclaude.cli.engine import contract, orca
+from superclaude.cli.engine.contract import ModuleContext
+
+COORD = "run_aaaaaaaaaaaa"
+ORIGIN = "https://github.com/IronbellyOrg/IronClaude.git\n"
+MATCH = {"id": COORD, "objective": "COORD-IronClaude: relay"}
+FIVE = [
+    {"id": f"run_{n:012x}", "objective": f"worker {n}"} for n in range(1, 6)
+]  # the 5 Runs of a scan
+
+
+class Host:
+    """Patches the two process starters of the lookup and records each argv."""
+
+    def __init__(
+        self,
+        monkeypatch,
+        tmp_path,
+        *,
+        runs=(MATCH,),
+        origin=ORIGIN,
+        git_code=0,
+        git_error=None,
+        list_reply=None,
+        list_error=None,
+    ):
+        self.root = tmp_path / "checkout"
+        self.root.mkdir()
+        self.runs, self.origin = list(runs), origin
+        self.git_code, self.git_error = git_code, git_error
+        self.list_reply, self.list_error = list_reply, list_error
+        self.git: list[list[str]] = []
+        self.orca: list[list[str]] = []
+        self.on_git = None  # a hook that runs when git is called (to move the clock)
+        monkeypatch.setattr(subprocess, "run", self.run_git)
+        monkeypatch.setattr(orca, "orca_runner", self.run_orca)
+
+    def run_git(self, argv, **kwargs):
+        self.git.append(list(argv))
+        if self.on_git:
+            self.on_git()
+        if self.git_error is not None:
+            raise self.git_error
+        return SimpleNamespace(returncode=self.git_code, stdout=self.origin, stderr="")
+
+    def run_orca(self, argv):
+        self.orca.append(list(argv))
+        if self.list_error is not None:
+            raise self.list_error
+        if self.list_reply is not None:
+            return self.list_reply
+        return 0, json.dumps({"ok": True, "result": {"runs": self.runs}})
+
+    def ctx(self, left=100.0) -> ModuleContext:
+        return ModuleContext(
+            now=None,  # unused by the lookup
+            deadline=time.monotonic() + left,
+            root=self.root,
+            state_dir=self.root,
+            params={},
+        )
+
+
+def found(host, left=100.0):
+    return target.find_coordinator_run(host.ctx(left))
+
+
+def test_the_one_coordinator_run_is_found_among_five_other_runs(monkeypatch, tmp_path):
+    host = Host(monkeypatch, tmp_path, runs=[*FIVE, MATCH])
+
+    result = found(host)
+
+    assert (result.kind, result.run_id) == ("found", COORD)
+
+
+def test_the_coordinator_run_is_found_whatever_a_scan_holds(monkeypatch, tmp_path):
+    """The lookup reads the Run list itself: it needs no scan, and so no Run in ``scope.runs``."""
+    host = Host(monkeypatch, tmp_path, runs=[MATCH])
+
+    assert found(host).run_id == COORD
+
+
+def test_no_coordinator_run_is_missing(monkeypatch, tmp_path):
+    result = found(Host(monkeypatch, tmp_path, runs=FIVE))
+
+    assert result.kind == "missing" and "COORD-IronClaude" in result.message
+
+
+def test_two_coordinator_runs_are_ambiguous(monkeypatch, tmp_path):
+    second = {"id": "run_bbbbbbbbbbbb", "objective": "COORD-IronClaude"}
+
+    result = found(Host(monkeypatch, tmp_path, runs=[MATCH, second]))
+
+    assert result.kind == "ambiguous" and COORD in result.message
+
+
+def test_a_longer_project_name_and_another_projects_run_are_not_the_coordinator(
+    monkeypatch, tmp_path
+):
+    tools = {"id": "run_cccccccccccc", "objective": "COORD-IronClaude-tools: x"}
+    orca_run = {"id": "run_dddddddddddd", "objective": "COORD-IronOrca: relay"}
+
+    assert found(Host(monkeypatch, tmp_path, runs=[tools, orca_run])).kind == "missing"
+
+
+def test_a_malformed_run_row_is_unreadable(monkeypatch, tmp_path):
+    host = Host(monkeypatch, tmp_path, runs=["not a row"])
+
+    assert found(host).kind == "unreadable"
+
+
+@pytest.mark.parametrize(
+    "kwargs",
+    [
+        {"list_reply": (3, "")},  # a nonzero exit
+        {"list_reply": (0, "not json")},
+        {"list_reply": (0, json.dumps({"ok": False}))},
+        {"list_error": subprocess.TimeoutExpired("orca", 30)},
+        {"list_error": FileNotFoundError("orca")},
+        {"list_error": OSError("boom")},
+    ],
+    ids=["exit", "not-json", "not-ok", "timeout", "no-orca", "oserror"],
+)
+def test_an_unreadable_run_list_is_unreadable_and_sends_nothing(
+    monkeypatch, tmp_path, kwargs
+):
+    host = Host(monkeypatch, tmp_path, **kwargs)
+
+    result = found(host)
+
+    assert result.kind == "unreadable" and result.run_id is None
+    assert all(argv[:2] != ["orchestration", "send"] for argv in host.orca)
+
+
+@pytest.mark.parametrize(
+    "kwargs",
+    [
+        {"git_code": 128},
+        {"origin": "/srv/git/IronClaude.git\n"},  # not a GitHub URL
+        {"git_error": subprocess.TimeoutExpired("git", 10)},
+        {"git_error": FileNotFoundError("git")},
+    ],
+    ids=["git-failed", "not-github", "git-timeout", "no-git"],
+)
+def test_an_unreadable_origin_is_unreadable_and_asks_orca_nothing(
+    monkeypatch, tmp_path, kwargs
+):
+    host = Host(monkeypatch, tmp_path, **kwargs)
+
+    result = found(host)
+
+    assert result.kind == "unreadable" and result.run_id is None
+    assert host.orca == []  # no name, so no Run list is read
+
+
+def test_with_less_than_the_orca_timeout_left_no_process_starts(monkeypatch, tmp_path):
+    host = Host(monkeypatch, tmp_path)
+
+    result = found(host, left=5.0)
+
+    assert (result.kind, result.message) == ("unreadable", "not enough time left")
+    assert host.git == [] and host.orca == []
+
+
+def test_time_that_passes_during_the_git_read_stops_the_orca_read(
+    monkeypatch, tmp_path
+):
+    """F-06: the clock is read again before the 30 s Orca call, not only at the start."""
+    host = Host(monkeypatch, tmp_path)
+    clock = {"now": 1000.0}
+    monkeypatch.setattr(contract.time, "monotonic", lambda: clock["now"])
+    ctx = ModuleContext(
+        now=None, deadline=1000.0 + 35.0, root=host.root, state_dir=host.root, params={}
+    )
+    host.on_git = lambda: clock.update(
+        now=1010.0
+    )  # the git read "took" 10 s: 25 s left
+
+    result = target.find_coordinator_run(ctx)
+
+    assert (result.kind, result.message) == ("unreadable", "not enough time left")
+    assert len(host.git) == 1 and host.orca == []
+
+
+def test_the_two_argv_it_runs_are_exactly_these(monkeypatch, tmp_path):
+    host = Host(monkeypatch, tmp_path)
+
+    found(host)
+
+    assert host.git == [["git", "-C", str(host.root), "remote", "get-url", "origin"]]
+    assert host.orca == [["orchestration", "run-list", "--json"]]
+
+
+def test_a_relative_root_is_made_absolute_for_the_git_read(monkeypatch, tmp_path):
+    host = Host(monkeypatch, tmp_path)
+    monkeypatch.chdir(tmp_path)
+    ctx = ModuleContext(
+        now=None,
+        deadline=time.monotonic() + 100,
+        root=host.root.relative_to(tmp_path),
+        state_dir=host.root,
+        params={},
+    )
+
+    assert target.find_coordinator_run(ctx).run_id == COORD
+    assert host.git[0][2] == str(host.root)
diff --git a/tests/engine/test_callsite_inventory.py b/tests/engine/test_callsite_inventory.py
index df12220d9..dce640c67 100644
--- a/tests/engine/test_callsite_inventory.py
+++ b/tests/engine/test_callsite_inventory.py
@@ -39,6 +39,8 @@ READ, GIT = ask_module.ASK_READ_ORCA, ask_module.ASK_READ_GIT
 CONTROL, SEND = ask_module.ASK_CONTROL, ask_module.ASK_SEND
 RUN_LEDGER = sweep_module.RUN_LEDGER_ORCA
 WATCH = watch_policy.WATCH_SEND
+WATCH_READ = watch_policy.WATCH_READ_ORCA
+WATCH_GIT = watch_policy.WATCH_READ_GIT
 POLICIES = {
     "read": READ,
     "git": GIT,
@@ -46,6 +48,8 @@ POLICIES = {
     "send": SEND,
     "ledger": RUN_LEDGER,
     "watch_send": WATCH,
+    "watch_read": WATCH_READ,
+    "watch_git": WATCH_GIT,
 }
 
 FILES = [*sorted((CLI / "asks").glob("*.py")), CLI / "sweep" / "ledger.py"]
@@ -62,6 +66,8 @@ CALLS = {
     ("asks/relay.py", "orca_send", "send_runner", 1): "send",
     ("asks/relay.py", "origin_repo_name", "subprocess.run", 1): "git",
     ("coord_watch/send.py", "send_wake", "send_runner", 1): "watch_send",
+    ("coord_watch/target.py", "find_coordinator_run", "read_runner", 1): "watch_read",
+    ("coord_watch/target.py", "_origin_name", "subprocess.run", 1): "watch_git",
     ("sweep/ledger.py", "_fetch_workers", "_call", 1): "ledger",
     ("sweep/ledger.py", "build_ledger", "_call", 3): "ledger",
 }
@@ -121,7 +127,7 @@ def problems(sites: list[Site]) -> list[str]:
             if "send" in argv and (s.path, s.func) not in SEND_SITES:
                 found.append(f"{s.path}:{s.line} sends outside the send policy")
             elif policy is not None:
-                words = argv[1:] if policy == "git" else argv
+                words = argv[1:] if policy in ("git", "watch_git") else argv
                 if not shape_ok(POLICIES[policy], words):
                     found.append(
                         f"{s.path}:{s.line} {s.func} {argv} is outside the {policy} policy"
@@ -264,6 +270,55 @@ def test_the_wake_send_fits_the_watch_policy_and_is_the_only_other_send(
         assert not shape_ok(other, tuple(argv))
 
 
+def test_the_watcher_run_lookup_fits_the_two_read_policies(monkeypatch, tmp_path):
+    from superclaude.cli.coord_watch import target
+
+    seen, runner = recorder(
+        lambda argv: {
+            "ok": True,
+            "result": {"runs": [{"id": RUN, "objective": "COORD-IronClaude"}]},
+        }
+    )
+    git: list[list[str]] = []
+
+    def fake_git(argv, **kw):
+        git.append(list(argv))
+        return SimpleNamespace(
+            returncode=0, stdout="https://github.com/IronbellyOrg/IronClaude.git\n"
+        )
+
+    monkeypatch.setattr(engine_orca, "orca_runner", runner)
+    monkeypatch.setattr(target.subprocess, "run", fake_git)
+    ctx = ModuleContext(
+        now=datetime.now(timezone.utc),
+        deadline=time.monotonic() + 100,
+        root=tmp_path,
+        state_dir=tmp_path,
+        params={},
+    )
+
+    assert target.find_coordinator_run(ctx).run_id == RUN
+
+    assert seen == [["orchestration", "run-list", "--json"]]
+    assert git == [["git", "-C", str(tmp_path), "remote", "get-url", "origin"]]
+    check(WATCH_READ, seen[0])
+    check(WATCH_GIT, git[0][1:])
+    for other in (
+        WATCH,
+        SEND,
+        CONTROL,
+    ):  # neither read is a send, and no send fits a read
+        assert not shape_ok(other, tuple(seen[0]))
+    assert not shape_ok(WATCH_READ, tuple(SEND_SHAPE))
+
+
+SEND_SHAPE = (
+    *("orchestration", "send", "--to", f"run:{RUN}", "--type", "status"),
+    *("--subject", "s", "--body", "b", "--payload", "{}", "--from", "coord-watch"),
+    "--json",
+)
+
+
 def test_a_send_in_another_function_of_the_watcher_fails_the_inventory(tmp_path):
     base = collect(FILES, CLI)
     rogue = tmp_path / "rogue.py"
diff --git a/tests/engine/test_callsite_static.py b/tests/engine/test_callsite_static.py
index 374a87d03..60b7be6d0 100644
--- a/tests/engine/test_callsite_static.py
+++ b/tests/engine/test_callsite_static.py
@@ -20,6 +20,8 @@ from .test_callsite_inventory import (
     RUN_LEDGER,
     SEND,
     WATCH,
+    WATCH_GIT,
+    WATCH_READ,
 )
 
 VERBS = {"orchestration", "worktree", "terminal", "automations", "git"}
@@ -51,7 +53,11 @@ def misfits(source: str, family: str) -> list[str]:
         if family == "ledger":
             fits = shape_ok(RUN_LEDGER, argv)
         elif family == "watch":
-            fits = shape_ok(WATCH, argv)
+            fits = (
+                shape_ok(WATCH_GIT, argv[1:])
+                if argv[0] == "git"
+                else shape_ok(WATCH, argv) or shape_ok(WATCH_READ, argv)
+            )
         elif argv[0] == "git":
             fits = shape_ok(GIT, argv[1:])
         else:
@@ -76,9 +82,9 @@ def test_every_watcher_literal_argv_fits_the_wake_policy():
         source = path.read_text(encoding="utf-8")
         assert misfits(source, "watch") == [], path.name
         found += len(argv_literals(source))
-    assert (
-        found == 1
-    )  # the one send of send.py; a second argv literal must be looked at
+    # the send of send.py plus the run-list and the origin read of target.py; a fourth argv
+    # literal must be looked at
+    assert found == 3
 
 
 def test_a_watcher_literal_outside_the_wake_policy_is_flagged():
@@ -100,7 +106,8 @@ def test_the_git_call_is_seen_here_and_is_the_only_one():
         if argv[0] == "git"
     ]
     assert [(n, a) for n, _, a in gits] == [
-        ("relay.py", ("git", "remote", "get-url", "origin"))
+        ("relay.py", ("git", "remote", "get-url", "origin")),
+        ("target.py", ("git", "-C", None, "remote", "get-url", "origin")),
     ]
 
 
Delta diff from the previous reviewed tree (empty on the first review): 
Earlier blocking findings of this start (empty on the first review): 
Saved-probe re-check hit locations (may be empty): 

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
