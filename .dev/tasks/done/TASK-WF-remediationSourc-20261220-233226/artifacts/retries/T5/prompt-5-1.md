f281d1134c05ba60768ed2f55d6de6c7cefe3762
Review one task for spec compliance.

Task brief: ## Task 5: Add the frozen worktree cases and run the sweep suite in tests/sweep/test_classify.py

Covers: REQ-1363002

Depends on: Task 3, Task 4

In `tests/sweep/test_classify.py`, directly after `test_fr013_frozen_row_makes_its_worktree_a_frozen_plan` (line 2207), add two tests that use the same builders (`orca`, `contract`, `run`, `sweep_input`, `wtree`, `by_id`, `make_ctx`). The first has one Orca row `D1` with `worktree_path="/w1"` and `task_spec_text` naming `--report-dir /w1/.dev/reports/run`, plus an exempt `failed` contract (reason `E-NO-SOURCE`) at `/w1/.dev/reports/run/return-contract.yaml`; assert `by_id(result)["orca:D1"].policy is None`, that the worktree `/w1` has `frozen is None` and that its `removable_reason` is not "frozen plan". The second adds a second Orca row `D2` in the same worktree `/w1` whose `task_spec_text` names `--report-dir /w1/.dev/reports/run2` and whose contract is `failed` with reason `E-QA-FAIL`; assert `D1` has policy None, `D2` has policy `"frozen"`, the worktree `/w1` has `frozen is True` and `(removable, removable_reason) == ("no", "frozen plan")`, so an exempt refusal never lifts a freeze that another row proves. Then run the whole sweep suite and the linters. After all edits (F-2), run `uv run --extra dev mypy src/superclaude/cli/sweep/classify.py tests/sweep/test_classify.py` and save its output to `./artifacts/t5-mypy-after.txt`.

Acceptance criteria:
- Both new tests exist as separate tests and pass: one exempt row alone leaves its worktree not frozen, and an exempt row beside a frozen row in the same worktree leaves it frozen with the "frozen plan" removal reason.
- `uv run pytest tests/sweep -q` passes.
- `make lint` passes and `uv run ruff format --check src/superclaude/cli/sweep/classify.py tests/sweep/test_classify.py` reports no change.
- `./artifacts/t5-mypy-after.txt` records the baseline error count, the after error count, the mypy version and the exit status, and no error line present after (compared without line numbers) is absent from `./artifacts/t1-mypy-before.txt` (F-2).
- The diff touches only `src/superclaude/cli/sweep/classify.py` and `tests/sweep/test_classify.py` (plus this package's `./artifacts/`).
Global constraints: 
- Edit only `src/superclaude/cli/sweep/classify.py` and `tests/sweep/test_classify.py`. Do not edit `src/superclaude/core/WORKER-CONTRACT.md`, `src/superclaude/cli/sweep/report.py`, `contract.py`, `models.py`, anything under `src/superclaude/cli/coord_watch/` or `src/superclaude/cli/observe/`, any documentation file, or any pipeline or dispatch wiring. The `policy` value set stays `frozen` or none, so those consumers need no change.
- The exemption is narrow and compares whole tokens by equality against the four codes `E-NO-SOURCE`, `E-SOURCE-MISSING`, `E-LEGACY` and `E-PLAN-NOT-REVIEWED` (`src/superclaude/core/WORKER-CONTRACT.md`, line 355). Never match by substring. `E-NO-RULING`, `E-HALT-QA`, `E-NO-TASKS` and every other code stay frozen, and the `E-RESUME-NEEDED` behaviour does not change.
- A record that names an exempt code and a freezing code, for example `E-NO-SOURCE E-QA-FAIL`, stays frozen. A blocked `/sc:implement` record that names no code at all stays frozen (the control at `tests/sweep/test_classify.py`, line 455).
- Run Python and tests only through `uv run`. Task-owned evidence goes under `./artifacts/` in this package. The read-only probe `.dev/troubleshoot/bug-sweep-labels-refused-implement-briefs-20261220222645/artifacts/probe_policy.py` and its pre-fix output `probe_before.txt` and `probe_before_ref.txt` in the same folder already exist; do not edit them.
- The review of the finished change (post-execution reflect and the pull request reviewers) must include both files listed above.
Start sha: f281d1134c05ba60768ed2f55d6de6c7cefe3762
Diff against the start snapshot: diff --git a/.dev/tasks/to-do/TASK-WF-remediationSourc-20261220-233226/artifacts/t5-checks.log b/.dev/tasks/to-do/TASK-WF-remediationSourc-20261220-233226/artifacts/t5-checks.log
new file mode 100644
index 000000000..8e79d9673
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-remediationSourc-20261220-233226/artifacts/t5-checks.log
@@ -0,0 +1,17 @@
+$ uv run pytest tests/sweep -q
+tests/sweep/test_watch_contract.py ..................................... [ 98%]
+.................                                                        [100%]
+
+============================ 1416 passed in 13.75s =============================
+$ make lint
+
+=== Summary ===
+  Errors:   0
+  Warnings: 5
+  ✅ PASS — architecture policy compliant (5 warning(s))
+Running linter...
+uv run ruff check .
+All checks passed!
+make_lint_exit=0
+$ uv run ruff format --check src/superclaude/cli/sweep/classify.py tests/sweep/test_classify.py
+2 files already formatted
diff --git a/.dev/tasks/to-do/TASK-WF-remediationSourc-20261220-233226/artifacts/t5-mypy-after.txt b/.dev/tasks/to-do/TASK-WF-remediationSourc-20261220-233226/artifacts/t5-mypy-after.txt
new file mode 100644
index 000000000..66d12cf8a
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-remediationSourc-20261220-233226/artifacts/t5-mypy-after.txt
@@ -0,0 +1,78 @@
+mypy_version: mypy 2.5.0 (compiled: yes)
+mypy_exit_status: 1
+baseline_error_count: 68
+after_error_count: 68
+normalised_after_errors_absent_from_baseline: 0
+--- raw mypy output (after all edits) ---
+src/superclaude/cli/sweep/classify.py:1124: error: Incompatible types in assignment (expression has type "tuple[str, ...]", variable has type "list[str]")  [assignment]
+src/superclaude/cli/sweep/classify.py:1137: error: No overload variant of "__add__" of "tuple" matches argument type "list[str]"  [operator]
+src/superclaude/cli/sweep/classify.py:1137: note: Possible overload variants:
+src/superclaude/cli/sweep/classify.py:1137: note:     def __add__(self, tuple[str, ...], /) -> tuple[str, ...]
+src/superclaude/cli/sweep/classify.py:1137: note:     def [_T] __add__(self, tuple[_T, ...], /) -> tuple[str | _T, ...]
+src/superclaude/cli/sweep/classify.py:1139: error: Argument 2 to "_force_unknown" has incompatible type "list[str]"; expected "tuple[str, ...]"  [arg-type]
+tests/sweep/test_classify.py:119: error: Returning Any from function declared to return "datetime"  [no-any-return]
+tests/sweep/test_classify.py:175: error: Argument 1 to "SessionRow" has incompatible type "**dict[str, str | None]"; expected "str"  [arg-type]
+tests/sweep/test_classify.py:175: error: Argument 1 to "SessionRow" has incompatible type "**dict[str, str | None]"; expected "bool | None"  [arg-type]
+tests/sweep/test_classify.py:175: error: Argument 1 to "SessionRow" has incompatible type "**dict[str, str | None]"; expected "OrcaObservation | None"  [arg-type]
+tests/sweep/test_classify.py:175: error: Argument 1 to "SessionRow" has incompatible type "**dict[str, str | None]"; expected "ContractRecord | None"  [arg-type]
+tests/sweep/test_classify.py:175: error: Argument 1 to "SessionRow" has incompatible type "**dict[str, str | None]"; expected "Path | None"  [arg-type]
+tests/sweep/test_classify.py:175: error: Argument 1 to "SessionRow" has incompatible type "**dict[str, str | None]"; expected "datetime | None"  [arg-type]
+tests/sweep/test_classify.py:175: error: Argument 1 to "SessionRow" has incompatible type "**dict[str, str | None]"; expected "int | None"  [arg-type]
+tests/sweep/test_classify.py:175: error: Argument 1 to "SessionRow" has incompatible type "**dict[str, str | None]"; expected "tuple[AskEvidence, ...]"  [arg-type]
+tests/sweep/test_classify.py:175: error: Argument 1 to "SessionRow" has incompatible type "**dict[str, str | None]"; expected "bool"  [arg-type]
+tests/sweep/test_classify.py:265: error: Returning Any from function declared to return "tuple[str, ...]"  [no-any-return]
+tests/sweep/test_classify.py:627: error: Argument 1 to "orca" has incompatible type "**dict[str, object]"; expected "str"  [arg-type]
+tests/sweep/test_classify.py:652: error: Argument 1 to "orca" has incompatible type "**dict[str, object]"; expected "str"  [arg-type]
+tests/sweep/test_classify.py:655: error: Argument 1 to "orca" has incompatible type "**dict[str, object]"; expected "str"  [arg-type]
+tests/sweep/test_classify.py:662: error: Argument 1 to "orca" has incompatible type "**dict[str, object]"; expected "str"  [arg-type]
+tests/sweep/test_classify.py:918: error: "object" has no attribute "__iter__"; maybe "__dir__" or "__str__"? (not iterable)  [attr-defined]
+tests/sweep/test_classify.py:1686: error: Argument 2 to "tail" has incompatible type "**dict[str, datetime]"; expected "bool"  [arg-type]
+tests/sweep/test_classify.py:1686: error: Argument 2 to "tail" has incompatible type "**dict[str, datetime]"; expected "tuple[AskEvidence, ...]"  [arg-type]
+tests/sweep/test_classify.py:1703: error: Argument 2 to "tail" has incompatible type "**dict[str, datetime]"; expected "bool"  [arg-type]
+tests/sweep/test_classify.py:1703: error: Argument 2 to "tail" has incompatible type "**dict[str, datetime]"; expected "tuple[AskEvidence, ...]"  [arg-type]
+tests/sweep/test_classify.py:1713: error: Argument 2 to "tail" has incompatible type "**dict[str, datetime]"; expected "bool"  [arg-type]
+tests/sweep/test_classify.py:1713: error: Argument 2 to "tail" has incompatible type "**dict[str, datetime]"; expected "tuple[AskEvidence, ...]"  [arg-type]
+tests/sweep/test_classify.py:1745: error: Argument 2 to "tail" has incompatible type "**dict[str, datetime]"; expected "bool"  [arg-type]
+tests/sweep/test_classify.py:1773: error: Argument 2 to "tail" has incompatible type "**dict[str, datetime]"; expected "bool"  [arg-type]
+tests/sweep/test_classify.py:1773: error: Argument 2 to "tail" has incompatible type "**dict[str, datetime]"; expected "tuple[AskEvidence, ...]"  [arg-type]
+tests/sweep/test_classify.py:1792: error: Argument 2 to "tail" has incompatible type "**dict[str, datetime]"; expected "bool"  [arg-type]
+tests/sweep/test_classify.py:1792: error: Argument 2 to "tail" has incompatible type "**dict[str, datetime]"; expected "tuple[AskEvidence, ...]"  [arg-type]
+tests/sweep/test_classify.py:1805: error: Argument 2 to "tail" has incompatible type "**dict[str, datetime]"; expected "bool"  [arg-type]
+tests/sweep/test_classify.py:1805: error: Argument 2 to "tail" has incompatible type "**dict[str, datetime]"; expected "tuple[AskEvidence, ...]"  [arg-type]
+tests/sweep/test_classify.py:1816: error: Argument 2 to "tail" has incompatible type "**dict[str, datetime]"; expected "bool"  [arg-type]
+tests/sweep/test_classify.py:1816: error: Argument 2 to "tail" has incompatible type "**dict[str, datetime]"; expected "tuple[AskEvidence, ...]"  [arg-type]
+tests/sweep/test_classify.py:1825: error: Argument 2 to "tail" has incompatible type "**dict[str, datetime]"; expected "bool"  [arg-type]
+tests/sweep/test_classify.py:1825: error: Argument 2 to "tail" has incompatible type "**dict[str, datetime]"; expected "tuple[AskEvidence, ...]"  [arg-type]
+tests/sweep/test_classify.py:1836: error: Argument 2 to "tail" has incompatible type "**dict[str, datetime]"; expected "bool"  [arg-type]
+tests/sweep/test_classify.py:1836: error: Argument 2 to "tail" has incompatible type "**dict[str, datetime]"; expected "tuple[AskEvidence, ...]"  [arg-type]
+tests/sweep/test_classify.py:1849: error: Argument 2 to "tail" has incompatible type "**dict[str, datetime]"; expected "bool"  [arg-type]
+tests/sweep/test_classify.py:1849: error: Argument 2 to "tail" has incompatible type "**dict[str, datetime]"; expected "tuple[AskEvidence, ...]"  [arg-type]
+tests/sweep/test_classify.py:1859: error: Argument 2 to "tail" has incompatible type "**dict[str, datetime]"; expected "bool"  [arg-type]
+tests/sweep/test_classify.py:1859: error: Argument 2 to "tail" has incompatible type "**dict[str, datetime]"; expected "tuple[AskEvidence, ...]"  [arg-type]
+tests/sweep/test_classify.py:1870: error: Argument 2 to "tail" has incompatible type "**dict[str, datetime]"; expected "bool"  [arg-type]
+tests/sweep/test_classify.py:1870: error: Argument 2 to "tail" has incompatible type "**dict[str, datetime]"; expected "tuple[AskEvidence, ...]"  [arg-type]
+tests/sweep/test_classify.py:1951: error: Argument 2 to "tail" has incompatible type "**dict[str, datetime]"; expected "bool"  [arg-type]
+tests/sweep/test_classify.py:1951: error: Argument 2 to "tail" has incompatible type "**dict[str, datetime]"; expected "tuple[AskEvidence, ...]"  [arg-type]
+tests/sweep/test_classify.py:2047: error: Argument 2 to "tail" has incompatible type "**dict[str, datetime]"; expected "bool"  [arg-type]
+tests/sweep/test_classify.py:2047: error: Argument 2 to "tail" has incompatible type "**dict[str, datetime]"; expected "tuple[AskEvidence, ...]"  [arg-type]
+tests/sweep/test_classify.py:2081: error: Argument 2 to "tail" has incompatible type "**dict[str, datetime]"; expected "bool"  [arg-type]
+tests/sweep/test_classify.py:2081: error: Argument 2 to "tail" has incompatible type "**dict[str, datetime]"; expected "tuple[AskEvidence, ...]"  [arg-type]
+tests/sweep/test_classify.py:2099: error: Argument 2 to "tail" has incompatible type "**dict[str, datetime]"; expected "bool"  [arg-type]
+tests/sweep/test_classify.py:2099: error: Argument 2 to "tail" has incompatible type "**dict[str, datetime]"; expected "tuple[AskEvidence, ...]"  [arg-type]
+tests/sweep/test_classify.py:2108: error: Argument 2 to "tail" has incompatible type "**dict[str, datetime]"; expected "bool"  [arg-type]
+tests/sweep/test_classify.py:2108: error: Argument 2 to "tail" has incompatible type "**dict[str, datetime]"; expected "tuple[AskEvidence, ...]"  [arg-type]
+tests/sweep/test_classify.py:2137: error: Argument 2 to "tail" has incompatible type "**dict[str, datetime]"; expected "bool"  [arg-type]
+tests/sweep/test_classify.py:2137: error: Argument 2 to "tail" has incompatible type "**dict[str, datetime]"; expected "tuple[AskEvidence, ...]"  [arg-type]
+tests/sweep/test_classify.py:2148: error: Argument 2 to "tail" has incompatible type "**dict[str, datetime]"; expected "bool"  [arg-type]
+tests/sweep/test_classify.py:2148: error: Argument 2 to "tail" has incompatible type "**dict[str, datetime]"; expected "tuple[AskEvidence, ...]"  [arg-type]
+tests/sweep/test_classify.py:2167: error: Argument 2 to "tail" has incompatible type "**dict[str, datetime]"; expected "bool"  [arg-type]
+tests/sweep/test_classify.py:2167: error: Argument 2 to "tail" has incompatible type "**dict[str, datetime]"; expected "tuple[AskEvidence, ...]"  [arg-type]
+tests/sweep/test_classify.py:2179: error: Argument 2 to "tail" has incompatible type "**dict[str, datetime]"; expected "bool"  [arg-type]
+tests/sweep/test_classify.py:2179: error: Argument 2 to "tail" has incompatible type "**dict[str, datetime]"; expected "tuple[AskEvidence, ...]"  [arg-type]
+tests/sweep/test_classify.py:2210: error: Argument 1 to "WorktreeState" has incompatible type "**dict[str, object]"; expected "str"  [arg-type]
+tests/sweep/test_classify.py:2210: error: Argument 1 to "WorktreeState" has incompatible type "**dict[str, object]"; expected "bool"  [arg-type]
+tests/sweep/test_classify.py:2210: error: Argument 1 to "WorktreeState" has incompatible type "**dict[str, object]"; expected "bool | None"  [arg-type]
+tests/sweep/test_classify.py:2210: error: Argument 1 to "WorktreeState" has incompatible type "**dict[str, object]"; expected "tuple[str, ...]"  [arg-type]
+tests/sweep/test_classify.py:2210: error: Argument 1 to "WorktreeState" has incompatible type "**dict[str, object]"; expected "tuple[PackageRecord, ...]"  [arg-type]
+tests/sweep/test_classify.py:2210: error: Argument 1 to "WorktreeState" has incompatible type "**dict[str, object]"; expected "str | None"  [arg-type]
+Found 68 errors in 2 files (checked 2 source files)
diff --git a/tests/sweep/test_classify.py b/tests/sweep/test_classify.py
index 5930b90a2..30b1a1b05 100644
--- a/tests/sweep/test_classify.py
+++ b/tests/sweep/test_classify.py
@@ -2382,6 +2382,72 @@ def test_fr013_frozen_row_makes_its_worktree_a_frozen_plan(now):
     assert by_id(result)["orca:D1"].safe.worktree == "no"
 
 
+def test_an_exempt_refusal_alone_does_not_freeze_its_worktree(now):
+    host = orca(
+        "D1",
+        worktree_path="/w1",
+        task_spec_text="--report-dir /w1/.dev/reports/run",
+    )
+    refused = contract(
+        "failed",
+        path="/w1/.dev/reports/run/return-contract.yaml",
+        reason="E-NO-SOURCE",
+    )
+    result = run(
+        sweep_input(
+            now, orca_rows=(host,), contracts=(refused,), worktrees=(wtree("/w1"),)
+        ),
+        make_ctx(now),
+    )
+    (first,) = result.worktrees
+    d1 = by_id(result)["orca:D1"]
+    assert d1.row.contract is not None  # the exempt contract reached the row
+    assert d1.row.contract.reason == "E-NO-SOURCE"
+    assert d1.policy is None
+    assert first.frozen is None
+    assert first.removable_reason != "frozen plan"
+
+
+def test_an_exempt_refusal_never_lifts_a_freeze_another_row_proves(now):
+    first_host = orca(
+        "D1",
+        worktree_path="/w1",
+        task_spec_text="--report-dir /w1/.dev/reports/run",
+    )
+    second_host = orca(
+        "D2",
+        worktree_path="/w1",
+        task_spec_text="--report-dir /w1/.dev/reports/run2",
+    )
+    refused = contract(
+        "failed",
+        path="/w1/.dev/reports/run/return-contract.yaml",
+        reason="E-NO-SOURCE",
+    )
+    frozen = contract(
+        "failed",
+        path="/w1/.dev/reports/run2/return-contract.yaml",
+        reason="E-QA-FAIL",
+    )
+    result = run(
+        sweep_input(
+            now,
+            orca_rows=(first_host, second_host),
+            contracts=(refused, frozen),
+            worktrees=(wtree("/w1"),),
+        ),
+        make_ctx(now),
+    )
+    (only,) = result.worktrees
+    rows = by_id(result)
+    assert rows["orca:D1"].row.contract.reason == "E-NO-SOURCE"
+    assert rows["orca:D2"].row.contract.reason == "E-QA-FAIL"
+    assert rows["orca:D1"].policy is None
+    assert rows["orca:D2"].policy == "frozen"
+    assert only.frozen is True
+    assert (only.removable, only.removable_reason) == ("no", "frozen plan")
+
+
 def test_fr005_three_workers_two_worktrees_one_active_person_session(now, path_a):
     workers = [
         orca(f"D{i}", session_join=f"sess-w{i}", worktree_path=f"/w{1 + i % 2}")

Codegraph context
index_state: fresh
checked_at: 2026-12-20T23:38:02Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1363
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1363
call codegraph only when index_state: fresh, never to widen scope
Task 5 adds new tests only; no production symbol changed, so Q2b lists no dependents.
Context for the diff-scope criterion: files changed by the whole run so far, from the T1 start snapshot 4f2e9c396686681175ab04897509cc81257de9e2 to the current tree (git diff --name-only, leaving out this package and the .dev/issues, .dev/troubleshoot and .dev/tasks/archive bookkeeping):
src/superclaude/cli/sweep/classify.py
tests/sweep/test_classify.py
Package files changed (under ./artifacts/ and the ledger) are the package own evidence and are allowed by the criterion.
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
