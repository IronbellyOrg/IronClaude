8e361d61d9a30cecee2c5e2a5457615bc85ae1eb
Review one task for spec compliance.

Task brief: 
## Task 1: Move the fixture `clean_claude_home` to `tests/cli/eval/conftest.py`, add the fixture `inject_executor` there, and add the guard test `test_injected_executor_still_reports_pass`

Source items 6 and the fourth row of the test table. `tests/cli/eval/test_eval_run.py` defines the fixture `clean_claude_home(monkeypatch, tmp_path)` (it replaces `Path.home` with a function that returns `tmp_path`, so the coverage check of `eval run` does not read the developer's own settings file). It is used only in that file. Parts 5 and 6 of issue 1763 need it, and a second fixture, in other test files.

(R2:M4) Before the first edit, save one run of `uv run pytest tests/cli/eval -q`, `make lint` and `uv run ruff format --check src/ tests/` as `./artifacts/t0-baseline.log`; "passed before" in this plan means this run.

Move the fixture, with its docstring, unchanged from `tests/cli/eval/test_eval_run.py` to `tests/cli/eval/conftest.py` (pytest finds it by name, so the tests in `test_eval_run.py` that request it need no edit). Remove from `test_eval_run.py` only what the move leaves unused.

Add the fixture `inject_executor` to `tests/cli/eval/conftest.py`. It requests `clean_claude_home` and `monkeypatch`, so every test that uses it is shielded from the developer's settings. It returns a function that takes one argument, a callable that builds an executor (an object with the methods `spawn`, `inject` and `observe` of the `LifecycleExecutor` protocol). That function replaces `superclaude.cli.eval.commands._resolve_executor_factory` (with `monkeypatch.setattr`) by a function returning a factory that accepts any keyword arguments, returns a new executor from the callable, and does not carry the attribute `produces_null_executor`. Its docstring says what it is for and that the factory is untagged on purpose.

Add the test `test_injected_executor_still_reports_pass(inject_executor, allowlisted_output_dir)` to `tests/cli/eval/test_eval_run.py`. It injects `commands_module._NullLifecycleExecutor` as the executor builder (the same canned behaviour as today, but through an untagged factory), runs `eval run --suite eval_smoke --output-dir <dir under allowlisted_output_dir> --parallel 1 --json` in process with `CliRunner` and `catch_exceptions=False`, and asserts: exit code `RUN_CLEAN_EXIT_CODE`; standard output (`result.stdout`) parses as JSON; the JSON has exactly three rows (R2:M2); every row has status `PASS`; `totals.passed` is 3; the text `NullLifecycleExecutor` is not in `result.stderr`. This is a guard: it passes before and after the product change of Task 3.

Acceptance criteria:
- (R2:M4) `./artifacts/t0-baseline.log` holds the output of the three baseline commands, taken before the first edit.
- `tests/cli/eval/conftest.py` defines `clean_claude_home` and `inject_executor`; `tests/cli/eval/test_eval_run.py` no longer defines `clean_claude_home`, and the fixture's body and docstring are the same text as before the move.
- `inject_executor` requests `clean_claude_home`; the factory it installs has no attribute `produces_null_executor`.
- `./artifacts/t1-eval-run.log` holds the output of `uv run pytest tests/cli/eval/test_eval_run.py -q` after the change: every test that passed before still passes, and `test_injected_executor_still_reports_pass` passes.
- `./artifacts/t1-collect.log` holds the output of `uv run pytest tests/cli/eval --collect-only -q` after the change and shows no collection error (the moved fixture is visible to every file of the folder).
- `uv run ruff check tests/cli/eval/conftest.py tests/cli/eval/test_eval_run.py` and `uv run ruff format --check` on the same two files pass.

AC ids (in source order):
T1.AC1: (R2:M4) `./artifacts/t0-baseline.log` holds the output of the three baseline commands, taken before the first edit.
T1.AC2: `tests/cli/eval/conftest.py` defines `clean_claude_home` and `inject_executor`; `tests/cli/eval/test_eval_run.py` no longer defines `clean_claude_home`, and the fixture's body and docstring are the same text as before the move.
T1.AC3: `inject_executor` requests `clean_claude_home`; the factory it installs has no attribute `produces_null_executor`.
T1.AC4: `./artifacts/t1-eval-run.log` holds the output of `uv run pytest tests/cli/eval/test_eval_run.py -q` after the change: every test that passed before still passes, and `test_injected_executor_still_reports_pass` passes.
T1.AC5: `./artifacts/t1-collect.log` holds the output of `uv run pytest tests/cli/eval --collect-only -q` after the change and shows no collection error (the moved fixture is visible to every file of the folder).
T1.AC6: `uv run ruff check tests/cli/eval/conftest.py tests/cli/eval/test_eval_run.py` and `uv run ruff format --check` on the same two files pass.

Global constraints: 
## Constraints

- Owner answer on how a not-run evaluation is reported, given in chat to the coordinator on 2026-12-25 at 20:41 UTC and relayed by the coordinator (message msg_ffa639bb0bef). The question put to the owner was: until the evaluation tool can really run evaluations, should `superclaude eval run` report each evaluation as skipped or as errored. The owner's own words, verbatim: "eval tool reports as skipped". So the shipped value of `_NOT_RUN` is the SKIPPED one. The ERRORED value is never shipped; it appears only as the second value in the test `test_not_run_status_is_one_switch`.
- Only these files change: `src/superclaude/cli/eval/commands.py`, `tests/cli/eval/conftest.py`, `tests/cli/eval/test_eval_run.py`, `tests/cli/eval/test_no_pty_exclusion.py`, `docs/eval/runtime.md`, `docs/eval/validation-commands.md`. Evidence goes under `./artifacts/`.
- Issue 924 also plans edits to `src/superclaude/cli/eval/commands.py`. The changes there stay small: one constant, one value read once, one branch in `run_one`, the warning condition, and the comments and docstrings that describe them.
- Not changed: the rule in `src/superclaude/cli/eval/runner.py` that an empty list of checks is PASS; `src/superclaude/cli/eval/coverage.py`; `src/superclaude/cli/eval/models.py`; the summary schema; `src/superclaude/cli/eval/pty/CHECKLIST.md`, `src/superclaude/cli/eval/pty/PROVENANCE.md`, `NOTICE`. No new field is added to any JSON output. The class `_NullLifecycleExecutor`, the function `_resolve_executor_factory` and its tag `produces_null_executor` stay.
- Not built: a real executor; connecting the checks of a suite file; `--no-mcp`.
- No real evaluation run and no model call. A run without an executor starts no model and is allowed.
- Texts outside the allowed files that describe the warning (`docs/user-guide/eval-pipeline.md`, `src/superclaude/agents/eval-run-reporter.md`, the files of `src/superclaude/skills/sc-cli-eval-protocol/`) are not changed here; the pull request names them as a follow-up.
- The pull request text is written at the pull request step, not by a task: one line for audit finding C-0379 (fixed, with the commit), the `summary.json` saved by Task 5, "Refs" with sub-issue 1828 and with issue 1763, and no closing word.
- The machine is busy: while building, run only the test files a task names (`uv run pytest <file> -q`). The full `uv run pytest tests/cli/eval -q`, `make lint` and `uv run ruff format --check src/ tests/` run twice: before the first edit as the baseline (Task 1, R2:M4) and in Task 5 before the commit.
- Use `uv` for every Python command.
- (R2:M3) Scheduling: this part may be built beside parts 2, 3, 4 and 7 of issue 1763, must not be built beside parts 5 and 6 (they need it), and merges first.

Start sha: 8e361d61d9a30cecee2c5e2a5457615bc85ae1eb
Diff against the start snapshot: 
diff --git a/tests/cli/eval/conftest.py b/tests/cli/eval/conftest.py
index ddfa3ce29..a98d3b8b2 100644
--- a/tests/cli/eval/conftest.py
+++ b/tests/cli/eval/conftest.py
@@ -20,6 +20,7 @@ import shutil
 import uuid
 from collections.abc import Callable
 from pathlib import Path
+from typing import Any
 
 import pytest
 
@@ -46,6 +47,49 @@ def allowlisted_output_dir() -> Path:
         shutil.rmtree(root, ignore_errors=True)
 
 
+@pytest.fixture
+def clean_claude_home(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> Path:
+    """Redirect ``Path.home()`` to ``tmp_path`` so the coverage gate is empty.
+
+    The FR-G5 coverage gate inside :func:`eval_run` reads
+    ``~/.claude/settings.json`` BEFORE worker dispatch. On a dev host with
+    matchers like ``mcp__auggie__.*`` the gate would fail because the
+    ``real`` suite's E1 has no inputs yet (T05.02 is deferred), so no
+    eval covers any matcher. Pointing ``$HOME`` at an empty directory
+    makes the gate treat the matcher set as empty, which always passes.
+    """
+    monkeypatch.setattr(Path, "home", classmethod(lambda cls: tmp_path))
+    return tmp_path
+
+
+@pytest.fixture
+def inject_executor(
+    clean_claude_home: Path, monkeypatch: pytest.MonkeyPatch
+) -> Callable[[Callable[[], Any]], None]:
+    """Return a function that makes ``eval run`` use a test's own executor.
+
+    Call it with a callable that builds an executor (an object with the
+    ``spawn``, ``inject`` and ``observe`` methods of ``LifecycleExecutor``).
+    It replaces ``commands._resolve_executor_factory`` so that ``eval run``
+    builds a new executor from that callable for every evaluation. The
+    factory is untagged on purpose: it does not carry
+    ``produces_null_executor``, so ``eval run`` treats it as a connected
+    executor. Requesting ``clean_claude_home`` shields every user of this
+    fixture from the developer's own settings file.
+    """
+
+    def install(build_executor: Callable[[], Any]) -> None:
+        def factory(**_kwargs: Any) -> Any:
+            return build_executor()
+
+        monkeypatch.setattr(
+            "superclaude.cli.eval.commands._resolve_executor_factory",
+            lambda: factory,
+        )
+
+    return install
+
+
 def _scratch_snapshot(root: Path = DEFAULT_SCRATCH_ROOT) -> set[str]:
     """Snapshot ``root`` for write-leak detection, minus other tests' fixture folders.
 
diff --git a/tests/cli/eval/test_eval_run.py b/tests/cli/eval/test_eval_run.py
index 146242acc..715f13814 100644
--- a/tests/cli/eval/test_eval_run.py
+++ b/tests/cli/eval/test_eval_run.py
@@ -35,6 +35,7 @@ PTY harness is required.
 from __future__ import annotations
 
 import json
+from collections.abc import Callable
 from pathlib import Path
 from typing import Any
 
@@ -114,26 +115,6 @@ D0072_SPEC_PATH: Path = (
 )
 
 
-# ---------------------------------------------------------------------------
-# Helpers
-# ---------------------------------------------------------------------------
-
-
-@pytest.fixture
-def clean_claude_home(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> Path:
-    """Redirect ``Path.home()`` to ``tmp_path`` so the coverage gate is empty.
-
-    The FR-G5 coverage gate inside :func:`eval_run` reads
-    ``~/.claude/settings.json`` BEFORE worker dispatch. On a dev host with
-    matchers like ``mcp__auggie__.*`` the gate would fail because the
-    ``real`` suite's E1 has no inputs yet (T05.02 is deferred), so no
-    eval covers any matcher. Pointing ``$HOME`` at an empty directory
-    makes the gate treat the matcher set as empty, which always passes.
-    """
-    monkeypatch.setattr(Path, "home", classmethod(lambda cls: tmp_path))
-    return tmp_path
-
-
 # ---------------------------------------------------------------------------
 # AC bullet 1 — `superclaude eval run --help` lists all 12 flags
 # ---------------------------------------------------------------------------
@@ -857,3 +838,38 @@ def test_run_emits_warning_when_null_lifecycle_executor_active(
         catch_exceptions=False,
     )
     assert "NullLifecycleExecutor" in (result.stderr or "")
+
+
+def test_injected_executor_still_reports_pass(
+    inject_executor: Callable[[Callable[[], Any]], None],
+    allowlisted_output_dir: Path,
+) -> None:
+    """A connected (untagged) executor still runs each evaluation to PASS.
+
+    Guard for issue 1763 part 01: only the tagged stand-in factory is
+    reported as not run. The same canned executor, injected through an
+    untagged factory, runs as before and prints no warning.
+    """
+    inject_executor(commands_module._NullLifecycleExecutor)
+    result = CliRunner().invoke(
+        eval_group,
+        [
+            "run",
+            "--suite",
+            "eval_smoke",
+            "--output-dir",
+            str(allowlisted_output_dir / "injected"),
+            "--parallel",
+            "1",
+            "--json",
+        ],
+        catch_exceptions=False,
+    )
+    assert result.exit_code == RUN_CLEAN_EXIT_CODE, result.stdout + (
+        result.stderr or ""
+    )
+    payload = json.loads(result.stdout)
+    assert len(payload["evals"]) == 3
+    assert [row["status"] for row in payload["evals"]] == ["PASS"] * 3
+    assert payload["totals"]["passed"] == 3
+    assert "NullLifecycleExecutor" not in (result.stderr or "")

--- new file (not in the start snapshot): .dev/tasks/to-do/TASK-WF-plan01NoFalsePas-20261225-213209/artifacts/t0-baseline.log ---
## uv run pytest tests/cli/eval -q (with -p no:cacheprovider, PYTHONDONTWRITEBYTECODE=1), HEAD 8683995c6, before the first edit
........................................................................ [  5%]
........................................................................ [ 10%]
........................................................................ [ 15%]
........................................................................ [ 20%]
........................................................................ [ 26%]
........................................................................ [ 31%]
........................................................................ [ 36%]
............................s.s......................................... [ 41%]
........................................................................ [ 46%]
........................................................................ [ 52%]
........................................................................ [ 57%]
........................................................................ [ 62%]
....................s................................................... [ 67%]
........................................................................ [ 72%]
........................................................................ [ 78%]
...............s........................................................ [ 83%]
........................................................................ [ 88%]
........................................................................ [ 93%]
........................................................................ [ 98%]
................                                                         [100%]
=============================== warnings summary ===============================
tests/ci_support/lanes.py:134
  /home/coder/workspaces/worktrees/IronClaude/issue-1763/tests/ci_support/lanes.py:134: UserWarning: /home/coder/workspaces/worktrees/IronClaude/issue-1763/tests/ci_support/lanes.yaml: exclusion path 'tests/sprint/test_property_based.py' does not exist under /home/coder/workspaces/worktrees/IronClaude/issue-1763
    return [e["path"] for e in load_lanes(path)["exclusions"] if e["kind"] == kind]

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
1380 passed, 4 skipped, 1 warning in 32.54s
rc=0

## make lint
  ✅ [Check 9]: sc:impact-protocol ends in -protocol
  ✅ [Check 9]: sc:implement-protocol ends in -protocol
  ✅ [Check 9]: sc:init-lite-protocol ends in -protocol
  ✅ [Check 9]: sc:issue-protocol ends in -protocol
  ✅ [Check 9]: sc:iteration-clickup-protocol ends in -protocol
  ✅ [Check 9]: sc:iteration-plan-protocol ends in -protocol
  ✅ [Check 9]: sc:pm-protocol ends in -protocol
  ✅ [Check 9]: sc:post-release-protocol ends in -protocol
  ✅ [Check 9]: sc:pr-submit-protocol ends in -protocol
  ✅ [Check 9]: sc:reflect-protocol ends in -protocol
  ✅ [Check 9]: sc:release-pipeline-protocol ends in -protocol
  ✅ [Check 9]: sc:release-prep-protocol ends in -protocol
  ✅ [Check 9]: sc:release-protocol ends in -protocol
  ✅ [Check 9]: sc:release-split-protocol ends in -protocol
  ✅ [Check 9]: sc:release-testing-protocol ends in -protocol
  ✅ [Check 9]: sc:spec-panel-stoprule-protocol ends in -protocol
  ✅ [Check 9]: sc:swarm-wizard-protocol ends in -protocol
  ✅ [Check 9]: sc:sweep-protocol ends in -protocol
  ✅ [Check 9]: sc:task-protocol ends in -protocol
  ✅ [Check 9]: sc:troubleshoot-protocol ends in -protocol
  ✅ [Check 9]: sc:validate-tests-protocol ends in -protocol
  ✅ [Check 9]: sc:workflow-protocol ends in -protocol

=== Check 10: Workspace Suffix Blocklist ===
  ✅ [Check 10]: no *-workspace directories under .claude/skills/

=== Check 11: Contract Constant Anti-Duplication (Contract #5 + #8) ===
  ✅ [Check 11]: no contract-constant duplications

=== Checks 5/7: NEEDS DESIGN (skipped) ===
  ℹ️  Check 5 (inline protocol detection) — pending design
  ℹ️  Check 7 (activation references correct skill) — pending design

=== Summary ===
  Errors:   0
  Warnings: 5
  ✅ PASS — architecture policy compliant (5 warning(s))
Running linter...
scripts/ruff.sh check .
All checks passed!
rc=0

## uv run ruff format --check src/ tests/
2488 files already formatted
rc=0

--- new file (not in the start snapshot): .dev/tasks/to-do/TASK-WF-plan01NoFalsePas-20261225-213209/artifacts/t1-eval-run.log ---
## uv run pytest tests/cli/eval/test_eval_run.py -q (after the Task 1 change)
......................                                                   [100%]
=============================== warnings summary ===============================
tests/ci_support/lanes.py:134
  /home/coder/workspaces/worktrees/IronClaude/issue-1763/tests/ci_support/lanes.py:134: UserWarning: /home/coder/workspaces/worktrees/IronClaude/issue-1763/tests/ci_support/lanes.yaml: exclusion path 'tests/sprint/test_property_based.py' does not exist under /home/coder/workspaces/worktrees/IronClaude/issue-1763
    return [e["path"] for e in load_lanes(path)["exclusions"] if e["kind"] == kind]

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
22 passed, 1 warning in 2.31s
rc=0
## uv run pytest tests/cli/eval/test_eval_run.py -q -k test_injected_executor_still_reports_pass -v
tests/ci_support/lanes.py:134
  /home/coder/workspaces/worktrees/IronClaude/issue-1763/tests/ci_support/lanes.py:134: UserWarning: /home/coder/workspaces/worktrees/IronClaude/issue-1763/tests/ci_support/lanes.yaml: exclusion path 'tests/sprint/test_property_based.py' does not exist under /home/coder/workspaces/worktrees/IronClaude/issue-1763
    return [e["path"] for e in load_lanes(path)["exclusions"] if e["kind"] == kind]

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
================= 1 passed, 21 deselected, 1 warning in 1.08s ==================

--- new file (not in the start snapshot): .dev/tasks/to-do/TASK-WF-plan01NoFalsePas-20261225-213209/artifacts/t1-collect.log ---
## uv run pytest tests/cli/eval --collect-only -q (after the Task 1 change)
tests/ci_support/lanes.py:134
  /home/coder/workspaces/worktrees/IronClaude/issue-1763/tests/ci_support/lanes.py:134: UserWarning: /home/coder/workspaces/worktrees/IronClaude/issue-1763/tests/ci_support/lanes.yaml: exclusion path 'tests/sprint/test_property_based.py' does not exist under /home/coder/workspaces/worktrees/IronClaude/issue-1763
    return [e["path"] for e in load_lanes(path)["exclusions"] if e["kind"] == kind]

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
1385 tests collected in 2.43s
rc=0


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
