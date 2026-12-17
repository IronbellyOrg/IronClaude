a4accd60388b02326b38fefbc0395af0df293369
Review one task for spec compliance.

Task brief: ## Task 6: Add the id-maker dependency and teach the test fakes the operation_id keyword

Depends on: Task 5

In `src/superclaude/cli/issue_watch/cycle.py` give the frozen dataclass `Deps` (line 840) the last field `new_operation_id: Callable[[datetime], str] = launch.new_operation_id`; the three constructors (`src/superclaude/cli/issue_watch/cli.py:69`, `tests/issue_watch/conftest.py:496`, `tests/issue_watch/test_first_run.py:124`) need no edit. In `tests/issue_watch/conftest.py` change `FakeLauncher.launch` (line 294) to accept the keyword-only `operation_id=None`, build its `argvs` entry with `retry_argv` when the id is set and `launch_argv` otherwise, record the id in a new list `operation_ids`, and keep `calls` as 4-tuples (tests index them, for example `calls[0][3]`). Make `make_deps` (line 478), which `GhWorld.deps` (line 777) also uses, pass a deterministic `new_operation_id` that returns `orca_id_at(when, n)` with a counter. The cycle does not pass an id yet, so no behaviour changes.

Acceptance criteria:
T6.AC1: A test in `tests/issue_watch/test_cycle.py` or `tests/issue_watch/test_launch.py` shows `Deps(...)` built without `new_operation_id` uses `launch.new_operation_id`, and `make_deps(...)` yields ids that match `ORCA_ID_PATTERN` and differ per call.
T6.AC2: A test shows `FakeLauncher.launch(..., operation_id=X)` records `X` in `operation_ids` and a 14-element argv in `argvs`, and a call without the keyword still records a 12-element argv.
T6.AC3: `uv run pytest tests/issue_watch -q` is green with no existing assertion changed.
Global constraints: ## Constraints

- Scope: Component B of the source design (its Stage 3, the build), its documentation changes (section 3.7) and the written procedure for the post-build smoke. Component A (the live-test harness) and Stage 2 (the owner's ruling `build`) are already delivered: the harness and evidence are in `.dev/issues/1062/live-test/`, and the three PASS rows and the `Ruling:` line are in `docs/designs/issue-watcher-live-test.md`. No task edits those files except the additive lines of Task 10 and the record entry and heading rename of Task 11.
- `AUTO_RETRY_ALLOWED` in `src/superclaude/cli/issue_watch/launch.py` stays False and `tests/issue_watch/test_auto_retry_gate.py` stays unedited and green.
- No config key, environment switch or toggle is added. `src/superclaude/cli/issue_watch/defaults.py` is not changed, `SCHEMA_VERSION` in `record.py` stays 3, and no reason is added to the closed audit reason table (`launch_unknown` already covers every `unknown` branch).
- Module boundaries stay as `tests/issue_watch/test_module_boundaries.py` has them: `launch.py` imports only `runner` and `_ORCA_CLIS` from `superclaude.cli.install_user_setup` besides the standard library, and `record.py` imports from `predicates` only.
- Python work uses `uv run` only (`uv run pytest tests/issue_watch -q`) and `make lint`. Each task writes its failing test first and ends with the suite green, except that Task 7 states when the suite turns green.
- A client-made operation id is observed behaviour with source support, not a promised Orca contract. The plan holds the post-build smoke as the last task (Task 11), which starts only after a run approval given in chat; no other task starts a real Orca session or touches the production cron. Task 10 writes its procedure only.
- Revert units: Tasks 1 and 2 revert alone. Tasks 3 and 4 revert together. Tasks 5 to 9 are one revert unit, because reverting only the launcher would leave saved ids that were never sent and `status` would print a replay for them.
Start sha: a4accd60388b02326b38fefbc0395af0df293369
Diff against the start snapshot: diff --git a/src/superclaude/cli/issue_watch/cycle.py b/src/superclaude/cli/issue_watch/cycle.py
index e784f898e..b92ae5fd6 100644
--- a/src/superclaude/cli/issue_watch/cycle.py
+++ b/src/superclaude/cli/issue_watch/cycle.py
@@ -848,6 +848,7 @@ class Deps:
     config: Config
     which: Callable[[str], str | None]
     host: str
+    new_operation_id: Callable[[datetime], str] = launch.new_operation_id
 
 
 @dataclass(frozen=True)
diff --git a/tests/issue_watch/conftest.py b/tests/issue_watch/conftest.py
index 9ae0f1d93..3b1ce552f 100644
--- a/tests/issue_watch/conftest.py
+++ b/tests/issue_watch/conftest.py
@@ -2,6 +2,7 @@
 
 from __future__ import annotations
 
+import itertools
 import json
 import shutil
 import sys
@@ -284,6 +285,7 @@ class FakeLauncher:
         self.on_call = on_call
         self.calls: list[tuple[str, str, str, float]] = []
         self.argvs: list[list[str]] = []
+        self.operation_ids: list[str | None] = []
         self._retry_outcomes = (
             retry_outcomes if callable(retry_outcomes) else list(retry_outcomes or [])
         )
@@ -292,12 +294,27 @@ class FakeLauncher:
         self.retry_argvs: list[list[str]] = []
 
     def launch(
-        self, orca: str, worktree: Path, prompt: str, timeout: float
+        self,
+        orca: str,
+        worktree: Path,
+        prompt: str,
+        timeout: float,
+        *,
+        operation_id: str | None = None,
     ) -> LaunchOutcome:
-        """Record the call, run ``on_call``, then raise or return the next outcome."""
-        argv = launch_argv(orca, worktree, prompt)
+        """Record the call, run ``on_call``, then raise or return the next outcome.
+
+        With ``operation_id`` the recorded argv is ``retry_argv`` (14 elements),
+        without it ``launch_argv`` (12). ``operation_ids`` holds the id of every
+        call, None when none was sent; ``calls`` stays a 4-tuple.
+        """
+        if operation_id is None:
+            argv = launch_argv(orca, worktree, prompt)
+        else:
+            argv = retry_argv(orca, worktree, prompt, operation_id)
         self.calls.append((orca, str(worktree), prompt, timeout))
         self.argvs.append(argv)
+        self.operation_ids.append(operation_id)
         if self.on_call is not None:
             self.on_call()
         if self.raises is not None:
@@ -502,8 +519,11 @@ def make_deps(
     The store is ``tmp_state`` and the audit log is in its directory. Defaults:
     an empty ``FakeRunner`` (every call is unexpected), a ``FakeLauncher`` that
     launches every time with a fresh operation id, ``FakeClock(CYCLE_NOW)``,
-    ``make_config(tmp_path)`` and ``default_which``.
+    ``make_config(tmp_path)`` and ``default_which``. The id maker returns
+    ``orca_id_at(when, n)`` with ``n`` counting up from 1, so ids are valid,
+    differ per call and sit at the time the cycle asks for.
     """
+    counter = itertools.count(1)
     return cycle.Deps(
         runner=FakeRunner() if runner is None else runner,
         store=tmp_state,
@@ -513,6 +533,7 @@ def make_deps(
         config=make_config(tmp_path) if config is None else config,
         which=default_which if which is None else which,
         host=host,
+        new_operation_id=lambda when: orca_id_at(when, next(counter)),
     )
 
 
diff --git a/tests/issue_watch/test_cycle.py b/tests/issue_watch/test_cycle.py
index 166de1bd8..bbecea460 100644
--- a/tests/issue_watch/test_cycle.py
+++ b/tests/issue_watch/test_cycle.py
@@ -21,9 +21,10 @@ from pathlib import Path
 
 import pytest
 
-from superclaude.cli.issue_watch import audit, cycle, github, record
+from superclaude.cli.issue_watch import audit, cycle, github, launch, predicates, record
 from superclaude.cli.issue_watch.launch import LaunchOutcome, RetryOutcome
 from superclaude.cli.issue_watch.predicates import (
+    ORCA_ID_PATTERN,
     ApproverSnapshot,
     format_utc,
     verdict,
@@ -9175,3 +9176,50 @@ def test_read_prompts_returns_a_valid_file_unchanged__i770(tmp_state):
     data = {"7": "/sc:issue --claim 7 --pipeline none --stage plan"}
     prompts.write_text(json.dumps(data), encoding="utf-8")
     assert cycle.read_prompts(tmp_state.state_dir) == data
+
+
+# ==============================================================================
+# Task 6 (issue 1062): the id-maker dependency and the launcher fake's keyword
+# ==============================================================================
+
+
+def test_deps_without_new_operation_id_uses_the_real_id_maker__i1062(
+    tmp_path, tmp_state
+):
+    deps = make_deps(tmp_path, tmp_state)
+    bare = cycle.Deps(
+        runner=deps.runner,
+        store=deps.store,
+        launcher=deps.launcher,
+        clock=deps.clock,
+        audit=deps.audit,
+        config=deps.config,
+        which=deps.which,
+        host=deps.host,
+    )
+    assert bare.new_operation_id is launch.new_operation_id
+
+
+def test_make_deps_ids_match_the_strict_pattern_and_differ_per_call__i1062(
+    tmp_path, tmp_state
+):
+    deps = make_deps(tmp_path, tmp_state)
+    ids = [deps.new_operation_id(CYCLE_NOW) for _ in range(3)]
+    assert all(ORCA_ID_PATTERN.fullmatch(i) for i in ids)
+    assert len(set(ids)) == 3
+    # the id's time stays at the time asked for
+    assert predicates.orca_id_time(ids[0]) - CYCLE_NOW < timedelta(seconds=1)
+
+
+def test_fake_launcher_records_the_operation_id_and_a_14_element_argv__i1062():
+    op_id = orca_id_at(CYCLE_NOW)
+    fake = FakeLauncher([launched_outcome(), launched_outcome()])
+    work = Path("/work/tree")
+    prompt = "/sc:issue --claim 9 --pipeline none --stage research"
+    fake.launch(ORCA_PATH, work, prompt, 120.0, operation_id=op_id)
+    fake.launch(ORCA_PATH, work, prompt, 120.0)
+    assert fake.operation_ids == [op_id, None]
+    assert len(fake.argvs[0]) == 14
+    assert fake.argvs[0][fake.argvs[0].index("--retry-launch") + 1] == op_id
+    assert len(fake.argvs[1]) == 12
+    assert all(len(call) == 4 for call in fake.calls)

Codegraph context
index_state: fresh
checked_at: 2026-12-11T18:31:23Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1062
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1062
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents not in the diff (Grep floor, word-boundary search of src/ and tests/ for each changed symbol; files in the touched set are left out):
- symbol Deps:
    src/superclaude/cli/issue_watch/dispatch.py:357:    deps_factory: Callable[[cycle.Config], cycle.Deps],
    src/superclaude/cli/issue_watch/first_run.py:188:    deps_factory: Callable[[cycle.Config], cycle.Deps],
    src/superclaude/cli/issue_watch/cli.py:66:def build_deps(config: cycle.Config) -> cycle.Deps:
    src/superclaude/cli/issue_watch/cli.py:67:    """Build the real ``Deps`` for one cycle (design 5.4, DF-45)."""
    src/superclaude/cli/issue_watch/cli.py:69:    return cycle.Deps(
    src/superclaude/cli/observe/commands.py:148:class Deps:
    src/superclaude/cli/observe/commands.py:165:def _policy_maker(options: Options, deps: Deps) -> Callable[[], Any]:
    src/superclaude/cli/observe/commands.py:179:def _build_source(options: Options, deps: Deps) -> Any:
    src/superclaude/cli/observe/commands.py:215:def _emit(text: str, deps: Deps) -> None:
    src/superclaude/cli/observe/commands.py:240:def _stdout_is_tty(deps: Deps) -> bool:
    src/superclaude/cli/observe/commands.py:259:def run_once(options: Options, deps: Deps) -> int:
    src/superclaude/cli/observe/commands.py:392:def run_interactive(options: Options, deps: Deps) -> int:
    src/superclaude/cli/observe/commands.py:430:def execute(options: Options, deps: Deps | None = None) -> int:
    src/superclaude/cli/observe/commands.py:436:    deps = deps or Deps()
    src/superclaude/cli/observe/commands.py:564:__all__ = ["Deps", "Options", "SystemClock", "execute", "observe_group", "run_loop"]
    tests/issue_watch/test_first_run.py:121:    def factory(self, cfg: cycle.Config) -> cycle.Deps:
    tests/issue_watch/test_first_run.py:125:        return cycle.Deps(
    tests/issue_watch/test_cli.py:971:# -- build_deps: the one production assembly of Deps (DF-45, Gate C fix C-12) ------
    tests/issue_watch/test_crash_injection.py:107:    def deps(self, store, launcher) -> cycle.Deps:
    tests/observe/test_commands.py:27:    Deps,
    tests/observe/test_commands.py:61:    return Deps(**base)
    tests/observe/test_commands.py:245:    code = execute(Options(), Deps(platform="win32", clock=fake_clock))
    tests/observe/test_commands.py:460:        deps = Deps(
    tests/observe/test_commands.py:488:    deps = Deps(  # no state_directory: the command resolves it through state_dir()
    tests/observe/test_commands.py:507:        Deps(clock=fake_clock, key_source=keys, screen_factory=FakeScreen),
- symbol FakeLauncher:
    tests/issue_watch/test_no_text.py:48:    FakeLauncher,
    tests/issue_watch/test_no_text.py:211:    launcher: FakeLauncher | None = None,
    tests/issue_watch/test_no_text.py:307:        self.launcher = FakeLauncher(_launched_every_time)
    tests/issue_watch/test_no_text.py:980:    launcher = FakeLauncher(_launched_every_time)
    tests/issue_watch/test_first_run.py:4:``FakeLauncher``, the label and field reads over a scripted runner. HOME and XDG are redirected
    tests/issue_watch/test_first_run.py:38:    FakeLauncher,
    tests/issue_watch/test_first_run.py:117:        self.launcher = FakeLauncher([launched_outcome()])
    tests/issue_watch/test_security_invariants.py:56:    FakeLauncher,
    tests/issue_watch/test_security_invariants.py:536:    fake_launcher = FakeLauncher()
    tests/issue_watch/test_security_invariants.py:1211:# is ``FakeLauncher`` or a real ``OrcaLauncher`` over a scripted ``FakeRunner``.
    tests/issue_watch/test_security_invariants.py:1328:    launcher = FakeLauncher(retry_outcomes=[launch.RetryOutcome("launched", "ok")])
    tests/issue_watch/test_security_invariants.py:1409:    launcher = FakeLauncher(retry_outcomes=[launch.RetryOutcome("launched", "ok")])
    tests/issue_watch/test_concurrency.py:6:``FakeLauncher`` (that is, while it holds the lock), writes ``worker1.holding``
    tests/issue_watch/test_concurrency.py:33:    FakeLauncher,
    tests/issue_watch/test_concurrency.py:110:        launcher = FakeLauncher(
    tests/issue_watch/test_crash_injection.py:6:``FileStore`` and a fresh ``FakeLauncher``. Across all six runs the launcher is
    tests/issue_watch/test_crash_injection.py:33:    FakeLauncher,
    tests/issue_watch/test_crash_injection.py:85:        self.crash_launcher = crash_launcher or FakeLauncher(_launched_every_time)
    tests/issue_watch/test_crash_injection.py:86:        self.rerun_launcher = FakeLauncher(_launched_every_time)
    tests/issue_watch/test_crash_injection.py:336:    boom = FakeLauncher(raises=RuntimeError("fake: launcher failed"))
    tests/issue_watch/test_crash_injection.py:409:    rig.rerun_launcher = FakeLauncher(_launched_every_time, retry_outcomes=[REPLAYED])
    tests/issue_watch/test_crash_injection.py:435:        crasher = FakeLauncher(
    tests/issue_watch/test_crash_injection.py:440:        crasher = FakeLauncher(_launched_every_time, retry_outcomes=[REPLAYED])
- symbol make_deps:
    tests/issue_watch/test_cli.py:49:    make_deps,
    tests/issue_watch/test_cli.py:933:    deps = make_deps(tmp_path, tmp_state, config=config)
    tests/issue_watch/test_concurrency.py:37:    make_deps,
    tests/issue_watch/test_concurrency.py:113:        deps = make_deps(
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
