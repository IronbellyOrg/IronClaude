f5b77777921a18b2fca0165b4467209f0c6d0cc8
Review one task for spec compliance.

Task brief: ## Task 1: Remove the `pytest.xfail` call from `tests/cli/eval/test_perf_home_setup.py` and add a test that an exceeded budget is a failure

Audit finding C-1048. `test_home_setup_p50_p95_under_15_parallel(tmp_path)` in `tests/cli/eval/test_perf_home_setup.py` measures the median time of `HomeIsolation.setup` and writes a report. Just before its final `assert p50 <= BUDGET_SEC`, an `if p50 > BUDGET_SEC:` block calls `pytest.xfail(...)`, so an exceeded budget is reported as an expected failure and the assertion can never fail. The function reads the module constants `BUDGET_SEC` and `N_ITERATIONS` when it runs, so a test can replace them with `monkeypatch.setattr` on the module.

First add the test `test_exceeded_budget_is_a_failure(tmp_path, monkeypatch)` to the same file, run the file and save the output. The test sets the module's `BUDGET_SEC` to a value below zero (for example `-1.0`) and `N_ITERATIONS` to `1`, removes the environment variable `T02_15_PERF_REPORT` with `monkeypatch.delenv(..., raising=False)` so the report goes to `tmp_path`, and calls `test_home_setup_p50_p95_under_15_parallel(tmp_path)` directly. It asserts that the call raises `AssertionError` whose message contains `NFR-PERF1 budget breached`. An expected-failure signal is not an `AssertionError`: `pytest.xfail` raises `pytest.xfail.Exception`, which would pass through `pytest.raises(AssertionError)` and make this new test report itself as an expected failure. So the test catches `pytest.xfail.Exception` around the call and turns it into a failure with `pytest.fail(...)`.

Then change the benchmark: delete the comment block and the `if p50 > BUDGET_SEC: pytest.xfail(...)` block that stand between the two sanity assertions and the final `assert p50 <= BUDGET_SEC`, and replace the comment with one that says the assertion decides. Keep the report being written before the assertion. Put the facts the deleted reason text carried (the p95 value, the sample count and the report path) into the message of the final assertion, so a failure still tells where the report is. Correct the texts that describe the old behaviour: the "Budget assertion" section of the module docstring (it says the test xfails on a slow host) and step 5 of the docstring of `test_home_setup_p50_p95_under_15_parallel` (it says the test xfails and mentions an unused wrapper). Both now say that an exceeded budget fails the test and that the report is written first. `pytest` stays imported (the file's other tests use `pytest.MonkeyPatch`).

Acceptance criteria:
- `./artifacts/t1-red.log` holds the output of `uv run pytest tests/cli/eval/test_perf_home_setup.py -q` taken after adding the new test and before changing the benchmark; it shows `test_exceeded_budget_is_a_failure` failing (not xfailed) and the three existing tests passing.
- `./artifacts/t1-green.log` holds the output of the same command after the change: 4 passed, none xfailed.
- `tests/cli/eval/test_perf_home_setup.py` holds no call of `pytest.xfail(` in `test_home_setup_p50_p95_under_15_parallel`; the only mention of `pytest.xfail` left in the file is the `pytest.xfail.Exception` catch in the new test.
- The module docstring and the docstring of `test_home_setup_p50_p95_under_15_parallel` no longer say that the test xfails on a slow host; they say an exceeded budget fails.
- `BUDGET_SEC`, `N_PARALLEL` and `N_ITERATIONS` are unchanged, and the report is still written before the budget assertion.
- The failure message of the budget assertion names p50, the budget, p95, the sample count and the report path.

AC ids: T1.AC1..ACn, the bullets under 'Acceptance criteria:' in order.
Global constraints: ## Constraints

- Only these files change: `tests/cli/eval/test_perf_home_setup.py`, `tests/cli/eval/test_panel_slots.py` (moved away), `tests/cli/reflect/test_panel_slots.py` (the moved file), `tests/ci_support/timings.json`. Evidence goes under `./artifacts/`.
- No file under `src/` changes. `BUDGET_SEC`, `N_PARALLEL` and `N_ITERATIONS` in `tests/cli/eval/test_perf_home_setup.py` keep their values (2.0, 15, 30).
- The moved file's content is not edited: the move is a pure rename.
- In `tests/ci_support/timings.json` only the one entry of the moved file changes (its key and its position); no number in the file changes and no other entry moves.
- No real evaluation run and no model call.
- The machine is busy: while building, run only the test files a task names (`uv run pytest <file> -q`). The full `uv run pytest tests/cli/eval -q`, `make lint` and `uv run ruff format --check src/ tests/` run once, before the commit.
- Use `uv` for every Python command.
Start sha: f5b77777921a18b2fca0165b4467209f0c6d0cc8
Diff against the start snapshot: diff --git a/tests/cli/eval/test_perf_home_setup.py b/tests/cli/eval/test_perf_home_setup.py
index 59674a5e2..b53a04683 100644
--- a/tests/cli/eval/test_perf_home_setup.py
+++ b/tests/cli/eval/test_perf_home_setup.py
@@ -39,12 +39,11 @@ tracked evidence file by hand).
 Budget assertion
 ================
 
-The final assertion checks p50 <= ``BUDGET_SEC`` (2.0s). On a slow
-host the test xfails (``strict=False``) with the recorded p50 so the
-report is still produced. The xfail path is the documented "host
-limitation" branch the acceptance criteria allow; CI environments that
-hit it must update the host hardening plan rather than relaxing the
-budget.
+The final assertion checks p50 <= ``BUDGET_SEC`` (2.0s). An exceeded
+budget fails the test, on a slow host too; it is never reported as an
+expected failure. The report is written before the assertion, so a
+failed run still leaves the measured numbers on disk, and the failure
+message names the report path.
 
 Cross-links
 ===========
@@ -63,6 +62,7 @@ import json
 import os
 import platform
 import statistics
+import sys
 import time
 from concurrent.futures import ThreadPoolExecutor, as_completed
 from pathlib import Path
@@ -174,9 +174,8 @@ def test_home_setup_p50_p95_under_15_parallel(tmp_path: Path) -> None:
     3. Compute p50/p95/min/max/mean over the flat sample array.
     4. Write the JSON report to the path returned by
        :func:`_report_destination` (parents created on demand).
-    5. Assert ``p50 <= BUDGET_SEC``. On a slow host this raises and
-       the test xfails (the wrapper :func:`pytest.xfail` is unused —
-       see the comment below).
+    5. Assert ``p50 <= BUDGET_SEC``. An exceeded budget fails the
+       test.
 
     The report is written *before* the assertion so a failed budget
     still leaves a perf.json on disk for trend tracking and host
@@ -251,24 +250,33 @@ def test_home_setup_p50_p95_under_15_parallel(tmp_path: Path) -> None:
     )
     assert all(d >= 0.0 for d in samples), "negative duration in samples"
 
-    # NFR-PERF1 budget check. xfail (non-strict) on slow hosts so the
-    # report still lands; CI matrices that consistently xfail must
-    # update the host hardening plan, not relax BUDGET_SEC.
-    if p50 > BUDGET_SEC:
-        pytest.xfail(
-            reason=(
-                f"NFR-PERF1 budget exceeded on this host: "
-                f"p50={p50:.3f}s > {BUDGET_SEC:.3f}s "
-                f"(p95={p95:.3f}s, n={n}). "
-                f"Report at {report_path!s}."
-            )
-        )
-
+    # NFR-PERF1 budget check. The assertion decides: an exceeded budget
+    # fails the test. The report is already on disk at this point.
     assert p50 <= BUDGET_SEC, (
-        f"NFR-PERF1 budget breached: p50={p50:.3f}s > {BUDGET_SEC:.3f}s"
+        f"NFR-PERF1 budget breached: p50={p50:.3f}s > {BUDGET_SEC:.3f}s "
+        f"(p95={p95:.3f}s, n={n}). Report at {report_path!s}."
     )
 
 
+def test_exceeded_budget_is_a_failure(
+    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
+) -> None:
+    """An exceeded budget fails the benchmark; it is not an expected failure."""
+
+    this_module = sys.modules[__name__]
+    monkeypatch.setattr(this_module, "BUDGET_SEC", -1.0)
+    monkeypatch.setattr(this_module, "N_ITERATIONS", 1)
+    monkeypatch.delenv("T02_15_PERF_REPORT", raising=False)
+
+    try:
+        with pytest.raises(AssertionError, match="NFR-PERF1 budget breached"):
+            test_home_setup_p50_p95_under_15_parallel(tmp_path)
+    except pytest.xfail.Exception as exc:
+        # The expected-failure signal is not an AssertionError; without this
+        # catch it would pass through and report this test as expected-failed.
+        pytest.fail(f"an exceeded budget was reported as an expected failure: {exc}")
+
+
 def test_report_destination_defaults_to_tmp_path(
     tmp_path: Path, monkeypatch: pytest.MonkeyPatch
 ) -> None:

--- new untracked file: .dev/tasks/to-do/TASK-WF-plan07SpeedBudge-20261225-192537/artifacts/t1-red.log ---
.F..                                                                     [100%]
=================================== FAILURES ===================================
______________________ test_exceeded_budget_is_a_failure _______________________
tests/cli/eval/test_perf_home_setup.py:285: in test_exceeded_budget_is_a_failure
    test_home_setup_p50_p95_under_15_parallel(tmp_path)
tests/cli/eval/test_perf_home_setup.py:259: in test_home_setup_p50_p95_under_15_parallel
    pytest.xfail(
E   _pytest.outcomes.XFailed: NFR-PERF1 budget exceeded on this host: p50=0.007s > -1.000s (p95=0.009s, n=15). Report at /tmp/pytest-of-coder/pytest-1509/test_exceeded_budget_is_a_fail0/perf.json.

During handling of the above exception, another exception occurred:
tests/cli/eval/test_perf_home_setup.py:289: in test_exceeded_budget_is_a_failure
    pytest.fail(f"an exceeded budget was reported as an expected failure: {exc}")
E   Failed: an exceeded budget was reported as an expected failure: NFR-PERF1 budget exceeded on this host: p50=0.007s > -1.000s (p95=0.009s, n=15). Report at /tmp/pytest-of-coder/pytest-1509/test_exceeded_budget_is_a_fail0/perf.json.
=============================== warnings summary ===============================
tests/ci_support/lanes.py:134
  /home/coder/workspaces/worktrees/IronClaude/issue-1763/tests/ci_support/lanes.py:134: UserWarning: /home/coder/workspaces/worktrees/IronClaude/issue-1763/tests/ci_support/lanes.yaml: exclusion path 'tests/sprint/test_property_based.py' does not exist under /home/coder/workspaces/worktrees/IronClaude/issue-1763
    return [e["path"] for e in load_lanes(path)["exclusions"] if e["kind"] == kind]

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
=========================== short test summary info ============================
FAILED tests/cli/eval/test_perf_home_setup.py::test_exceeded_budget_is_a_failure
1 failed, 3 passed, 1 warning in 2.65s
rc=1

--- new untracked file: .dev/tasks/to-do/TASK-WF-plan07SpeedBudge-20261225-192537/artifacts/t1-green.log ---
....                                                                     [100%]
=============================== warnings summary ===============================
tests/ci_support/lanes.py:134
  /home/coder/workspaces/worktrees/IronClaude/issue-1763/tests/ci_support/lanes.py:134: UserWarning: /home/coder/workspaces/worktrees/IronClaude/issue-1763/tests/ci_support/lanes.yaml: exclusion path 'tests/sprint/test_property_based.py' does not exist under /home/coder/workspaces/worktrees/IronClaude/issue-1763
    return [e["path"] for e in load_lanes(path)["exclusions"] if e["kind"] == kind]

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
4 passed, 1 warning in 2.43s
rc=0

Codegraph context
index_state: fresh
checked_at: 2026-12-25T19:31:45Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1763
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1763
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents not in the diff: none found (Grep over the repository outside .dev).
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
