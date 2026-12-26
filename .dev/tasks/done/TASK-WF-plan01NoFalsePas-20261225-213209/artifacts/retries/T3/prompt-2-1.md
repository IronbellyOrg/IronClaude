6cab0ca50b279ee62c88fc2516f2392a6dc702e9
Review one task for spec compliance.

Task brief: 
## Task 3: Add the constant `_NOT_RUN` to `src/superclaude/cli/eval/commands.py` and return a not-run row from `run_one` when no executor is connected

Depends on: Task 1

Source items 1, 2 and 4; audit finding C-0379. Today `eval_run` in `src/superclaude/cli/eval/commands.py` calls `_resolve_executor_factory()`, which returns a factory for the stand-in `_NullLifecycleExecutor` and tags it with `produces_null_executor = True`. The closure `run_one(spec)` first handles `--no-pty` (a row with status SKIPPED and reason `--no-pty`) and otherwise calls `_run_one_spec`, which makes a per-evaluation folder and a temporary HOME and runs the stand-in. The stand-in returns exit code 0 and there are no checks, so every row is PASS.

First add two tests to `tests/cli/eval/test_eval_run.py`, run the file and save the output (they must fail):

- `test_run_without_executor_never_reports_pass(clean_claude_home, allowlisted_output_dir)`: with `superclaude.cli.eval.commands._run_one_spec` replaced by a function that raises `AssertionError` (the pattern `tests/cli/eval/test_no_pty_exclusion.py` already uses), runs `eval run --suite eval_smoke --output-dir <dir> --json` in process. It asserts: exit code `RUN_CLEAN_EXIT_CODE`; the printed JSON has exactly three rows (R2:M2); no row of the printed JSON (`result.stdout`) has status `PASS`; `totals.passed` is 0; every row's status equals `commands_module._NOT_RUN["status"]`; the folder `homes` of the run folder (found with the file's helper `_find_run_dir`) has no entry; every row's `skip_reason` in the `summary.json` of the run folder contains `not authoritative`; the text of `summary.md` in the run folder contains `not authoritative`.
- `test_not_run_status_is_one_switch(value, ...)`, parametrized over the two values `{"status": "SKIPPED", "skip_reason": "not run: no executor is connected to eval run; this result is not authoritative"}` and `{"status": "ERRORED", "error_class": "builtins.NotImplementedError"}`: sets `commands_module._NOT_RUN` to the value with `monkeypatch.setattr`, runs the same command, and asserts for SKIPPED exit code `RUN_CLEAN_EXIT_CODE`, every row's `skip_reason` equal to the text and `error_class` null; for ERRORED exit code `RUN_FAILURES_EXIT_CODE`, every row's `error_class` equal to `builtins.NotImplementedError` and `skip_reason` null; and in both cases that the printed JSON has exactly three rows (R2:M2) and is valid against the summary schema (`Draft202012Validator(load_summary_schema())` with `load_summary_schema` from `superclaude.cli.eval.schemas`, the validator the file `tests/cli/eval/test_summary_schema.py` uses).

Then change `src/superclaude/cli/eval/commands.py`:

- Add at module level, next to `_resolve_executor_factory`, the constant `_NOT_RUN: dict[str, Any]` with the two keys `"status": "SKIPPED"` and `"skip_reason": "not run: no executor is connected to eval run; this result is not authoritative"`. A short comment says that this constant is the only place where the owner's choice of issue 1763 is written, and gives the other value (`{"status": "ERRORED", "error_class": "builtins.NotImplementedError"}`) as a comment.
- In `eval_run`, directly after `executor_factory = _resolve_executor_factory()`, read the tag once: `no_executor = getattr(executor_factory, "produces_null_executor", False)`.
- In `run_one`, after the `--no-pty` branch and before the call of `_run_one_spec`: when `no_executor` is true, return `EvalOutcome(eval_id=spec.id, title=spec.title, duration_sec=0.0, **_NOT_RUN)`. The `--no-pty` branch stays first, so its rows keep the reason `--no-pty`. A factory without the tag reaches `_run_one_spec` exactly as today.
- Correct the two docstrings that now say something untrue: step 3 of the docstring of `_run_one_spec` (it says every evaluation that is not skipped by `--no-pty` returns PASS through the stand-in) and the docstring of `_NullLifecycleExecutor` where it describes when its methods run. Both now say that `eval run` does not call the stand-in: with the tagged factory `run_one` returns the not-run row first. (R2:M5) Also correct the docstring of `eval_run`, the help text of `eval run` (`commands.py:1699-1700` says each spec runs in its own per-eval HOME; a not-run row gets none), and the docstring of `_resolve_executor_factory` (`commands.py:1420-1422` ties the tag to the warning only; it now also selects the not-run row).

Totals and the exit code follow from the status through the existing code (`_compute_run_stats` and the exit-code lines at the end of `eval_run`); they are not edited.

Acceptance criteria:
- `./artifacts/t3-red.log` holds the output of `uv run pytest tests/cli/eval/test_eval_run.py -q` taken after adding the two tests and before changing `commands.py`: `test_run_without_executor_never_reports_pass` and both cases of `test_not_run_status_is_one_switch` fail, and every other test of the file passes.
- `./artifacts/t3-green.log` holds the output of the same command after the change: all tests of the file pass, `test_injected_executor_still_reports_pass` among them.
- `src/superclaude/cli/eval/commands.py` holds exactly one definition of `_NOT_RUN`, with status `SKIPPED` and the reason text of the source, word for word; the status and reason of a not-run row are written nowhere else in the file.
- `no_executor` is assigned once in `eval_run`, directly after `executor_factory` (B1: the old read in the warning condition stays until Task 4).
- A run with `--no-pty` still gives rows with `skip_reason` equal to `--no-pty`: `test_run_no_pty_full_suite_skips_every_eval` and `test_run_real_suite_no_pty_skips_e1_and_exits_clean` in `tests/cli/eval/test_eval_run.py` pass unchanged.
- `./artifacts/t3-dependents.log` holds the output of `uv run pytest tests/cli/eval/test_no_pty_exclusion.py tests/cli/eval/test_orchestrator.py tests/cli/eval/test_exit_codes.py tests/cli/eval/test_retention_policy.py tests/cli/eval/test_single_command.py tests/cli/eval/test_home_isolation_extend.py -q`: nothing that passed before fails (these files call or replace `_run_one_spec` or `_resolve_executor_factory`, or run the command).
- `git diff` of `src/superclaude/cli/eval/commands.py` shows no change outside the constant, the one read of the tag, the branch in `run_one` and the docstrings named above (R2:M5).
- Start state: none, reads no runtime id at start: src/superclaude/cli/eval/commands.py:1681

AC ids (in source order):
T3.AC1: `./artifacts/t3-red.log` holds the output of `uv run pytest tests/cli/eval/test_eval_run.py -q` taken after adding the two tests and before changing `commands.py`: `test_run_without_executor_never_reports_pass` and both cases of `test_not_run_status_is_one_switch` fail, and every other test of the file passes.
T3.AC2: `./artifacts/t3-green.log` holds the output of the same command after the change: all tests of the file pass, `test_injected_executor_still_reports_pass` among them.
T3.AC3: `src/superclaude/cli/eval/commands.py` holds exactly one definition of `_NOT_RUN`, with status `SKIPPED` and the reason text of the source, word for word; the status and reason of a not-run row are written nowhere else in the file.
T3.AC4: `no_executor` is assigned once in `eval_run`, directly after `executor_factory` (B1: the old read in the warning condition stays until Task 4).
T3.AC5: A run with `--no-pty` still gives rows with `skip_reason` equal to `--no-pty`: `test_run_no_pty_full_suite_skips_every_eval` and `test_run_real_suite_no_pty_skips_e1_and_exits_clean` in `tests/cli/eval/test_eval_run.py` pass unchanged.
T3.AC6: `./artifacts/t3-dependents.log` holds the output of `uv run pytest tests/cli/eval/test_no_pty_exclusion.py tests/cli/eval/test_orchestrator.py tests/cli/eval/test_exit_codes.py tests/cli/eval/test_retention_policy.py tests/cli/eval/test_single_command.py tests/cli/eval/test_home_isolation_extend.py -q`: nothing that passed before fails (these files call or replace `_run_one_spec` or `_resolve_executor_factory`, or run the command).
T3.AC7: `git diff` of `src/superclaude/cli/eval/commands.py` shows no change outside the constant, the one read of the tag, the branch in `run_one` and the docstrings named above (R2:M5).
T3.AC8: Start state: none, reads no runtime id at start: src/superclaude/cli/eval/commands.py:1681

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

Start sha: 6cab0ca50b279ee62c88fc2516f2392a6dc702e9
Diff against the start snapshot: 
diff --git a/src/superclaude/cli/eval/commands.py b/src/superclaude/cli/eval/commands.py
index 5c93f3673..c0c234c96 100644
--- a/src/superclaude/cli/eval/commands.py
+++ b/src/superclaude/cli/eval/commands.py
@@ -1388,10 +1388,13 @@ class _NullLifecycleExecutor:
     only operator-reachable green path is ``--no-pty``, which
     short-circuits every spec in ``real.yaml`` (DOC-OQ3 / R-077 tags
     every E1-E15 ``no_pty: skip``) **before** ``run_one`` calls
-    :func:`_run_one_spec`. The null executor's three methods therefore
-    only fire on synthetic tests or future suites whose specs are NOT
-    PTY-tagged; they return canned values so ``run_eval`` flows
-    end-to-end without spawning a subprocess.
+    :func:`_run_one_spec`. ``eval run`` does not call the null executor:
+    with the tagged factory of :func:`_resolve_executor_factory`,
+    ``run_one`` returns the ``--no-pty`` row or the not-run row
+    (:data:`_NOT_RUN`) first. Its
+    three methods only fire when a test injects it through an untagged
+    factory; they return canned values so ``run_eval`` flows end-to-end
+    without spawning a subprocess.
     """
 
     def spawn(self, ctx: ExecutorContext) -> None:
@@ -1418,8 +1421,10 @@ def _resolve_executor_factory() -> Callable[..., LifecycleExecutor]:
     monkeypatch this function to inject canned executors.
 
     The returned factory is tagged with ``produces_null_executor = True``
-    so the one-shot WARNING probe in ``run_eval`` can classify it
-    without instantiating an executor. Constructor side-effects in
+    so ``eval_run`` can classify it without instantiating an executor.
+    The tag selects the one-shot WARNING and the not-run row
+    (:data:`_NOT_RUN`) that ``run_one`` returns instead of running a
+    spec. Constructor side-effects in
     future real executors (PTY descriptors, helper threads, scratch
     dirs) would otherwise leak resources before orchestration starts.
     """
@@ -1431,6 +1436,19 @@ def _resolve_executor_factory() -> Callable[..., LifecycleExecutor]:
     return factory
 
 
+# How ``eval run`` reports an evaluation that did not run because no executor
+# is connected. This constant is the only place where the owner's choice of
+# issue 1763 is written. The other value would be
+# {"status": "ERRORED", "error_class": "builtins.NotImplementedError"}.
+_NOT_RUN: dict[str, Any] = {
+    "status": "SKIPPED",
+    "skip_reason": (
+        "not run: no executor is connected to eval run; "
+        "this result is not authoritative"
+    ),
+}
+
+
 def _run_one_spec(
     spec: EvalSpec,
     *,
@@ -1456,8 +1474,9 @@ def _run_one_spec(
        (run_id, eval_id)-deterministic and orthogonal across runs.
     3. Wires the executor + an empty ``expect_callables`` tuple. The
        expects resolver (manifest ``expects:`` row → callable) lands in
-       a follow-up; for now every spec that survives the ``--no-pty``
-       short-circuit returns PASS via the null executor.
+       a follow-up. ``eval run`` does not reach this function with the
+       null executor: with the tagged factory ``run_one`` returns the
+       ``--no-pty`` row or the not-run row (:data:`_NOT_RUN`) first.
     4. Folds ``timeout_mult`` into the runner's ``default_timeout_sec``
        so the operator's ``--timeout-mult`` scales every spec uniformly.
 
@@ -1696,10 +1715,12 @@ def eval_run(
 
     Wires the twelve FR-CLI1 flags to :class:`RunOrchestrator`,
     :class:`CapabilityGates`, the :class:`Reporter`, and the
-    :class:`DiskBudgetPoller`. Each spec is executed inside its own
-    per-eval HOME (``HomeIsolation``) under the resolved ``--output-dir``
-    so the AC12 scratch-root allowlist remains the single source of truth
-    for filesystem writes.
+    :class:`DiskBudgetPoller`. Each spec that runs is executed inside its
+    own per-eval HOME (``HomeIsolation``) under the resolved
+    ``--output-dir`` so the AC12 scratch-root allowlist remains the single
+    source of truth for filesystem writes. While no executor is connected
+    no spec runs: each spec not skipped by ``--no-pty`` is reported with
+    the not-run row (``_NOT_RUN``) and gets no per-eval HOME.
 
     Exit codes (design-spec §4):
 
@@ -1891,6 +1912,7 @@ def eval_run(
     # Per-eval worker closure
     # ------------------------------------------------------------------
     executor_factory = _resolve_executor_factory()
+    no_executor = getattr(executor_factory, "produces_null_executor", False)
 
     # M2: emit a one-shot stderr WARNING when the resolved factory returns
     # ``_NullLifecycleExecutor`` so operators cannot mistake null-runner
@@ -1938,6 +1960,10 @@ def eval_run(
                 artifacts={},
                 error_class=None,
             )
+        if no_executor:
+            return EvalOutcome(
+                eval_id=spec.id, title=spec.title, duration_sec=0.0, **_NOT_RUN
+            )
         return _run_one_spec(
             spec,
             run_id=run_id,
diff --git a/tests/cli/eval/test_eval_run.py b/tests/cli/eval/test_eval_run.py
index 715f13814..6fe9aae7b 100644
--- a/tests/cli/eval/test_eval_run.py
+++ b/tests/cli/eval/test_eval_run.py
@@ -42,18 +42,21 @@ from typing import Any
 import pytest
 import yaml
 from click.testing import CliRunner
+from jsonschema import Draft202012Validator
 
 from superclaude.cli.eval import commands as commands_module
 from superclaude.cli.eval.commands import (
     EVAL_NOT_FOUND_EXIT_CODE,
     HARD_FAIL_EXIT_CODE,
     RUN_CLEAN_EXIT_CODE,
+    RUN_FAILURES_EXIT_CODE,
     SCRATCH_ROOT_VIOLATION_EXIT_CODE,
     SUITE_NOT_FOUND_EXIT_CODE,
     eval_group,
 )
 from superclaude.cli.eval.loader import SUITE_LOADER_ERROR_EXIT_CODE
 from superclaude.cli.eval.orchestrator import RunOrchestrator
+from superclaude.cli.eval.schemas import load_summary_schema
 from superclaude.cli.eval.suites import SCHEMA_PATH
 
 REAL_SUITE_PATH: Path = SCHEMA_PATH.parent / "real.yaml"
@@ -873,3 +876,83 @@ def test_injected_executor_still_reports_pass(
     assert [row["status"] for row in payload["evals"]] == ["PASS"] * 3
     assert payload["totals"]["passed"] == 3
     assert "NullLifecycleExecutor" not in (result.stderr or "")
+
+
+_NOT_RUN_REASON = (
+    "not run: no executor is connected to eval run; this result is not authoritative"
+)
+
+
+def _run_smoke_json(output_dir: Path) -> Any:
+    """Run ``eval run --suite eval_smoke --json`` in process with no executor."""
+    return CliRunner().invoke(
+        eval_group,
+        ["run", "--suite", "eval_smoke", "--output-dir", str(output_dir), "--json"],
+        catch_exceptions=False,
+    )
+
+
+def test_run_without_executor_never_reports_pass(
+    clean_claude_home: Path,
+    allowlisted_output_dir: Path,
+    monkeypatch: pytest.MonkeyPatch,
+) -> None:
+    """With no executor connected no evaluation runs and none is PASS."""
+
+    def _exploding_worker(*args: Any, **kwargs: Any) -> Any:
+        raise AssertionError("eval run must not run a spec without an executor")
+
+    monkeypatch.setattr(commands_module, "_run_one_spec", _exploding_worker)
+    output_dir = allowlisted_output_dir / "not-run"
+    result = _run_smoke_json(output_dir)
+
+    assert result.exit_code == RUN_CLEAN_EXIT_CODE, result.stdout + (
+        result.stderr or ""
+    )
+    payload = json.loads(result.stdout)
+    assert len(payload["evals"]) == 3
+    statuses = [row["status"] for row in payload["evals"]]
+    assert "PASS" not in statuses
+    assert payload["totals"]["passed"] == 0
+    assert statuses == [commands_module._NOT_RUN["status"]] * 3
+
+    run_dir = _find_run_dir(output_dir)
+    assert list((run_dir / "homes").iterdir()) == []
+    on_disk = json.loads((run_dir / "summary.json").read_text(encoding="utf-8"))
+    assert len(on_disk["evals"]) == 3
+    for row in on_disk["evals"]:
+        assert "not authoritative" in row["skip_reason"]
+    assert "not authoritative" in (run_dir / "summary.md").read_text(encoding="utf-8")
+
+
+@pytest.mark.parametrize(
+    "value",
+    [
+        {"status": "SKIPPED", "skip_reason": _NOT_RUN_REASON},
+        {"status": "ERRORED", "error_class": "builtins.NotImplementedError"},
+    ],
+    ids=["skipped", "errored"],
+)
+def test_not_run_status_is_one_switch(
+    value: dict[str, Any],
+    clean_claude_home: Path,
+    allowlisted_output_dir: Path,
+    monkeypatch: pytest.MonkeyPatch,
+) -> None:
+    """``_NOT_RUN`` alone decides how a not-run evaluation is reported."""
+    monkeypatch.setattr(commands_module, "_NOT_RUN", value)
+    result = _run_smoke_json(allowlisted_output_dir / "switch")
+    payload = json.loads(result.stdout)
+
+    assert len(payload["evals"]) == 3
+    Draft202012Validator(load_summary_schema()).validate(payload)
+    if value["status"] == "SKIPPED":
+        assert result.exit_code == RUN_CLEAN_EXIT_CODE
+        for row in payload["evals"]:
+            assert row["skip_reason"] == _NOT_RUN_REASON
+            assert row["error_class"] is None
+    else:
+        assert result.exit_code == RUN_FAILURES_EXIT_CODE
+        for row in payload["evals"]:
+            assert row["error_class"] == "builtins.NotImplementedError"
+            assert row["skip_reason"] is None

--- new file (not in the start snapshot): .dev/tasks/to-do/TASK-WF-plan01NoFalsePas-20261225-213209/artifacts/t3-red.log ---
## uv run pytest tests/cli/eval/test_eval_run.py -q (two new tests added, commands.py not yet changed)
......................FFF                                                [100%]
=================================== FAILURES ===================================
E   AssertionError: {
E           "error_class": "builtins.AssertionError"
E           "error_class": "builtins.AssertionError"
E           "error_class": "builtins.AssertionError"
E   AttributeError: <module 'superclaude.cli.eval.commands' from '/home/coder/workspaces/worktrees/IronClaude/issue-1763/src/superclaude/cli/eval/commands.py'> has no attribute '_NOT_RUN'
E   AttributeError: <module 'superclaude.cli.eval.commands' from '/home/coder/workspaces/worktrees/IronClaude/issue-1763/src/superclaude/cli/eval/commands.py'> has no attribute '_NOT_RUN'
=============================== warnings summary ===============================
=========================== short test summary info ============================
FAILED tests/cli/eval/test_eval_run.py::test_run_without_executor_never_reports_pass
FAILED tests/cli/eval/test_eval_run.py::test_not_run_status_is_one_switch[skipped]
FAILED tests/cli/eval/test_eval_run.py::test_not_run_status_is_one_switch[errored]
3 failed, 22 passed, 1 warning in 2.37s
rc=1

--- new file (not in the start snapshot): .dev/tasks/to-do/TASK-WF-plan01NoFalsePas-20261225-213209/artifacts/t3-green.log ---
## uv run pytest tests/cli/eval/test_eval_run.py -q (after the commands.py change, rerun after the docstring fix of review r1-1)
    return [e["path"] for e in load_lanes(path)["exclusions"] if e["kind"] == kind]

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
25 passed, 1 warning in 1.97s
rc=0

--- new file (not in the start snapshot): .dev/tasks/to-do/TASK-WF-plan01NoFalsePas-20261225-213209/artifacts/t3-dependents.log ---
## uv run pytest tests/cli/eval/test_no_pty_exclusion.py tests/cli/eval/test_orchestrator.py tests/cli/eval/test_exit_codes.py tests/cli/eval/test_retention_policy.py tests/cli/eval/test_single_command.py tests/cli/eval/test_home_isolation_extend.py -q (after the commands.py change; t0-baseline.log shows the whole folder passing before)
83 passed, 3 skipped, 1 warning in 5.46s
rc=0


Delta diff from the previous reviewed tree (empty on the first review): 
diff --git a/.dev/tasks/to-do/TASK-WF-plan01NoFalsePas-20261225-213209/artifacts/t3-green.log b/.dev/tasks/to-do/TASK-WF-plan01NoFalsePas-20261225-213209/artifacts/t3-green.log
index cdf4d9892..8a1a9decb 100644
--- a/.dev/tasks/to-do/TASK-WF-plan01NoFalsePas-20261225-213209/artifacts/t3-green.log
+++ b/.dev/tasks/to-do/TASK-WF-plan01NoFalsePas-20261225-213209/artifacts/t3-green.log
@@ -1,6 +1,6 @@
-## uv run pytest tests/cli/eval/test_eval_run.py -q (after the commands.py change)
+## uv run pytest tests/cli/eval/test_eval_run.py -q (after the commands.py change, rerun after the docstring fix of review r1-1)
     return [e["path"] for e in load_lanes(path)["exclusions"] if e["kind"] == kind]
 
 -- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
-25 passed, 1 warning in 2.26s
+25 passed, 1 warning in 1.97s
 rc=0
diff --git a/src/superclaude/cli/eval/commands.py b/src/superclaude/cli/eval/commands.py
index 8b07416f2..c0c234c96 100644
--- a/src/superclaude/cli/eval/commands.py
+++ b/src/superclaude/cli/eval/commands.py
@@ -1390,7 +1390,8 @@ class _NullLifecycleExecutor:
     every E1-E15 ``no_pty: skip``) **before** ``run_one`` calls
     :func:`_run_one_spec`. ``eval run`` does not call the null executor:
     with the tagged factory of :func:`_resolve_executor_factory`,
-    ``run_one`` returns the not-run row (:data:`_NOT_RUN`) first. Its
+    ``run_one`` returns the ``--no-pty`` row or the not-run row
+    (:data:`_NOT_RUN`) first. Its
     three methods only fire when a test injects it through an untagged
     factory; they return canned values so ``run_eval`` flows end-to-end
     without spawning a subprocess.
@@ -1475,7 +1476,7 @@ def _run_one_spec(
        expects resolver (manifest ``expects:`` row → callable) lands in
        a follow-up. ``eval run`` does not reach this function with the
        null executor: with the tagged factory ``run_one`` returns the
-       not-run row (:data:`_NOT_RUN`) first.
+       ``--no-pty`` row or the not-run row (:data:`_NOT_RUN`) first.
     4. Folds ``timeout_mult`` into the runner's ``default_timeout_sec``
        so the operator's ``--timeout-mult`` scales every spec uniformly.
 
@@ -1718,8 +1719,8 @@ def eval_run(
     own per-eval HOME (``HomeIsolation``) under the resolved
     ``--output-dir`` so the AC12 scratch-root allowlist remains the single
     source of truth for filesystem writes. While no executor is connected
-    no spec runs: each is reported with the not-run row (``_NOT_RUN``)
-    and gets no per-eval HOME.
+    no spec runs: each spec not skipped by ``--no-pty`` is reported with
+    the not-run row (``_NOT_RUN``) and gets no per-eval HOME.
 
     Exit codes (design-spec §4):
 

Earlier blocking findings of this start (empty on the first review): 
F1.1 sev=blocking trigger=B2 ac=scope at=src/superclaude/cli/eval/commands.py:1720 anchor=src/superclaude/cli/eval/commands.py:1951 chk=n,y,n,n family=docstring-not-run-overclaim fix=Narrow the sentence to "each spec not skipped by --no-pty is reported with the not-run row (_NOT_RUN) and gets no per-eval HOME" first=A1 origin=new: The new `eval_run` docstring, which is also the `eval run` help text, says that while no executor is connected each spec is reported with the not-run row. With `--no-pty`, a spec tagged `no_pty: skip` gets the `--no-pty` row instead (line 1951); the task brief itself requires that ("The `--no-pty` branch stays first, so its rows keep the reason `--no-pty`").

Saved-probe re-check hit locations (may be empty): 
src/superclaude/cli/eval/commands.py:1393
src/superclaude/cli/eval/commands.py:1425
src/superclaude/cli/eval/commands.py:1479
src/superclaude/cli/eval/commands.py:1722
src/superclaude/cli/eval/commands.py:1723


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
