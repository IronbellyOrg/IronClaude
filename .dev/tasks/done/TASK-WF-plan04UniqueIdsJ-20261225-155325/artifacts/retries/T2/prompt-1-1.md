4cb70dc7b1d64ca0cded78b6163c492c9727e0f6
Review one task for spec compliance.

Task brief: 
## Task 2: Count TIMEOUT under `errors` in `render_junit_xml` in `src/superclaude/cli/eval/run_report.py`, and write the pull request notes

Depends on: Task 1

Audit finding C-0520. `render_junit_xml` writes a TIMEOUT row as an `<error>` entry (its own docstring says so), but the `failures` attribute of `<testsuite>` is `totals.failed + totals.timeout` and the `errors` attribute is `totals.errored + totals.interrupted`. With one FAIL and one TIMEOUT row the report says `failures="2"` and holds one `<failure>` entry.

First add `test_junit_totals_match_the_entries` to `tests/cli/eval/test_run_report.py`, run only this test and save the failing output. The file already has the helpers `_pass_outcome`, `_fail_outcome`, `_skipped_outcome` and `_summary` (which fills `RunTotals` from the statuses of the rows). The test builds one row for each of PASS, FAIL, ERRORED, TIMEOUT, INTERRUPTED and SKIPPED (the ERRORED, TIMEOUT and INTERRUPTED rows as `EvalOutcome(eval_id=..., title=..., status=..., duration_sec=1.0)`), renders the summary with `render_junit_xml`, parses it with `xml.etree.ElementTree`, and asserts: the `tests` attribute equals the number of `<testcase>` elements (6); the `failures` attribute equals the number of `testcase/failure` elements (1); the `errors` attribute equals the number of `testcase/error` elements (3); the `skipped` attribute equals the number of `testcase/skipped` elements (1).

Then change the two attribute lines in `render_junit_xml`: `failures` becomes `totals.failed`, `errors` becomes `totals.errored + totals.interrupted + totals.timeout`. Change nothing else in the function; its docstring already describes the entries correctly.

Write `./artifacts/pr-notes.md` for the pull request text. It holds one line for each of the audit findings C-0427 and C-0520 saying what changed, the lines `Refs IronbellyOrg/IronClaude#1831` and `Refs IronbellyOrg/IronClaude#1763`, and one line saying that a private suite file that repeats an id now stops loading with exit code 2.

Acceptance criteria:
- `./artifacts/t2-red.log` holds the output of `uv run pytest tests/cli/eval/test_run_report.py -q -k test_junit_totals_match_the_entries` taken before the change, showing the test failing on the `failures` total.
- `./artifacts/t2-green.log` holds the output of `uv run pytest tests/cli/eval/test_run_report.py tests/cli/eval/test_reporter.py tests/cli/eval/test_reporter_contract.py -q` after the change, with every test passing. These are the three test files that call `render_junit_xml`; the existing tests `test_junit_testsuite_attributes_reflect_counts` and `test_to_junit_matches_module_renderer` pass without an edit.
- `src/superclaude/cli/eval/reporter.py`, whose method `to_junit` calls `render_junit_xml`, is not edited.
- `./artifacts/pr-notes.md` exists and holds the two finding lines, the two `Refs` lines and the line about a private suite file.
- Before the commit, `uv run pytest tests/cli/eval -q`, `make lint` and `uv run ruff format --check src/ tests/` pass, and `git status --porcelain --untracked-files=all` lists, outside `.dev/`, only the four files under Constraints. If the full run or `make lint` fails only in files outside those four, edit nothing, record the failure in `./artifacts/pr-notes.md` and stop for the coordinator.
(AC ids: T2.AC1..T2.ACk, the bullets under 'Acceptance criteria:' in order.)

Global constraints: 
## Constraints

- Only these files change: `src/superclaude/cli/eval/loader.py`, `src/superclaude/cli/eval/run_report.py`, `tests/cli/eval/test_suite_loader.py`, `tests/cli/eval/test_run_report.py`. Evidence goes under `./artifacts/`.
- `src/superclaude/cli/eval/commands.py`, `src/superclaude/cli/eval/coverage.py`, `src/superclaude/cli/eval/reporter.py`, `src/superclaude/cli/eval/models.py` and every file under `src/superclaude/cli/eval/suites/` are not edited.
- The refusal uses the existing `SchemaError` class of `src/superclaude/cli/eval/loader.py`; no new exception class and no new exit code.
- No real evaluation run and no model call.
- The machine is busy: while building, run only the test files a task names (`uv run pytest <file> -q`). The full `uv run pytest tests/cli/eval -q`, `make lint` and `uv run ruff format --check src/ tests/` run once, before the commit.
- Use `uv` for every Python command.

Start sha: 4cb70dc7b1d64ca0cded78b6163c492c9727e0f6
Diff against the start snapshot: 
diff --git a/src/superclaude/cli/eval/run_report.py b/src/superclaude/cli/eval/run_report.py
index fb505d9cf..19a3aad90 100644
--- a/src/superclaude/cli/eval/run_report.py
+++ b/src/superclaude/cli/eval/run_report.py
@@ -281,8 +281,8 @@ def render_junit_xml(summary: RunSummary) -> str:
         attrib={
             "name": summary.suite,
             "tests": str(summary.counts.expanded_n_prime),
-            "failures": str(totals.failed + totals.timeout),
-            "errors": str(totals.errored + totals.interrupted),
+            "failures": str(totals.failed),
+            "errors": str(totals.errored + totals.interrupted + totals.timeout),
             "skipped": str(totals.skipped),
             "time": f"{summary.duration_sec:.3f}",
             "timestamp": summary.started_at,
diff --git a/tests/cli/eval/test_run_report.py b/tests/cli/eval/test_run_report.py
index 6cd5e7992..e0c08bd8e 100644
--- a/tests/cli/eval/test_run_report.py
+++ b/tests/cli/eval/test_run_report.py
@@ -413,6 +413,35 @@ def test_junit_testsuite_attributes_reflect_counts() -> None:
     assert root.attrib["skipped"] == "1"
 
 
+def test_junit_totals_match_the_entries() -> None:
+    """Each <testsuite> total equals the number of its child entries."""
+
+    def _other(eval_id: str, status: str) -> EvalOutcome:
+        return EvalOutcome(
+            eval_id=eval_id,
+            title=f"{eval_id} {status}",
+            status=status,
+            duration_sec=1.0,
+        )
+
+    summary = _summary(
+        evals=(
+            _pass_outcome("E1"),
+            _fail_outcome("E2"),
+            _other("E3", "ERRORED"),
+            _other("E4", "TIMEOUT"),
+            _other("E5", "INTERRUPTED"),
+            _skipped_outcome("E6"),
+        )
+    )
+    root = ET.fromstring(render_junit_xml(summary))
+
+    assert int(root.attrib["tests"]) == len(root.findall("testcase")) == 6
+    assert int(root.attrib["failures"]) == len(root.findall("testcase/failure")) == 1
+    assert int(root.attrib["errors"]) == len(root.findall("testcase/error")) == 3
+    assert int(root.attrib["skipped"]) == len(root.findall("testcase/skipped")) == 1
+
+
 # ---------------------------------------------------------------------------
 # Partial-summary path (SIGINT-style INTERRUPTED with finished_at='')
 # ---------------------------------------------------------------------------

--- output of: git diff --stat 4cb70dc7b1d64ca0cded78b6163c492c9727e0f6 -- src/superclaude/cli/eval/reporter.py src/superclaude/cli/eval/commands.py src/superclaude/cli/eval/coverage.py src/superclaude/cli/eval/models.py src/superclaude/cli/eval/suites (nothing between this line and the end line means no change) ---
--- end ---

--- untracked file, full contents: .dev/tasks/to-do/TASK-WF-plan04UniqueIdsJ-20261225-155325/artifacts/t2-red.log ---
F                                                                        [100%]
=================================== FAILURES ===================================
_____________________ test_junit_totals_match_the_entries ______________________
tests/cli/eval/test_run_report.py:437: in test_junit_totals_match_the_entries
    assert int(root.attrib["failures"]) == len(root.findall("testcase/failure")) == 1
E   AssertionError: assert 2 == 1
E    +  where 2 = int('2')
E    +  and   1 = len([<Element 'failure' at 0x7b4f81f571f0>])
E    +    where [<Element 'failure' at 0x7b4f81f571f0>] = <built-in method findall of xml.etree.ElementTree.Element object at 0x7b4f81f572e0>('testcase/failure')
E    +      where <built-in method findall of xml.etree.ElementTree.Element object at 0x7b4f81f572e0> = <Element 'testsuite' at 0x7b4f81f572e0>.findall
=============================== warnings summary ===============================
tests/ci_support/lanes.py:134
  /home/coder/workspaces/worktrees/IronClaude/issue-1763/tests/ci_support/lanes.py:134: UserWarning: /home/coder/workspaces/worktrees/IronClaude/issue-1763/tests/ci_support/lanes.yaml: exclusion path 'tests/sprint/test_property_based.py' does not exist under /home/coder/workspaces/worktrees/IronClaude/issue-1763
    return [e["path"] for e in load_lanes(path)["exclusions"] if e["kind"] == kind]

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
=========================== short test summary info ============================
FAILED tests/cli/eval/test_run_report.py::test_junit_totals_match_the_entries
1 failed, 19 deselected, 1 warning in 4.24s
rc=1

--- untracked file, full contents: .dev/tasks/to-do/TASK-WF-plan04UniqueIdsJ-20261225-155325/artifacts/t2-green.log ---
.................................................                        [100%]
=============================== warnings summary ===============================
tests/ci_support/lanes.py:134
  /home/coder/workspaces/worktrees/IronClaude/issue-1763/tests/ci_support/lanes.py:134: UserWarning: /home/coder/workspaces/worktrees/IronClaude/issue-1763/tests/ci_support/lanes.yaml: exclusion path 'tests/sprint/test_property_based.py' does not exist under /home/coder/workspaces/worktrees/IronClaude/issue-1763
    return [e["path"] for e in load_lanes(path)["exclusions"] if e["kind"] == kind]

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
49 passed, 1 warning in 2.26s
rc=0

--- untracked file, full contents: .dev/tasks/to-do/TASK-WF-plan04UniqueIdsJ-20261225-155325/artifacts/t2-full.log ---
........................................................................ [  5%]
........................................................................ [ 10%]
........................................................................ [ 15%]
........................................................................ [ 20%]
........................................................................ [ 25%]
........................................................................ [ 30%]
........................................................................ [ 35%]
........................s.s............................................. [ 40%]
........................................................................ [ 45%]
........................................................................ [ 51%]
........................................................................ [ 56%]
........................................................................ [ 61%]
................s....................................................... [ 66%]
........................................................................ [ 71%]
........................................................................ [ 76%]
.........................................s.............................. [ 81%]
........................................................................ [ 86%]
........................................................................ [ 91%]
........................................................................ [ 97%]
..........................................                               [100%]
=============================== warnings summary ===============================
tests/ci_support/lanes.py:134
  /home/coder/workspaces/worktrees/IronClaude/issue-1763/tests/ci_support/lanes.py:134: UserWarning: /home/coder/workspaces/worktrees/IronClaude/issue-1763/tests/ci_support/lanes.yaml: exclusion path 'tests/sprint/test_property_based.py' does not exist under /home/coder/workspaces/worktrees/IronClaude/issue-1763
    return [e["path"] for e in load_lanes(path)["exclusions"] if e["kind"] == kind]

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
1406 passed, 4 skipped, 1 warning in 30.13s
rc=0

--- untracked file, full contents: .dev/tasks/to-do/TASK-WF-plan04UniqueIdsJ-20261225-155325/artifacts/t2-format.log ---
2485 files already formatted
rc=0

--- untracked file, full contents: .dev/tasks/to-do/TASK-WF-plan04UniqueIdsJ-20261225-155325/artifacts/t2-status.log ---
 M src/superclaude/cli/eval/loader.py
 M src/superclaude/cli/eval/run_report.py
 M tests/cli/eval/test_run_report.py
 M tests/cli/eval/test_suite_loader.py
rc=0

--- untracked file, full contents: .dev/tasks/to-do/TASK-WF-plan04UniqueIdsJ-20261225-155325/artifacts/pr-notes.md ---
# Pull request notes for sub-issue 1831

- C-0427: the suite loader now refuses a suite file in which two evaluations have the same id, as written (before any capability check) or after the rows of `parameterize` are expanded (a written `E2.1` beside an `E2` with rows). The error is the existing `SchemaError` at `$.evals` and names every repeated id.
- C-0520: the XML test report counts a timed-out evaluation under `errors`, not `failures`, so each total of `<testsuite>` equals the number of its entries.
- A private suite file that repeats an id now stops loading with exit code 2.
- A suite addressed by name (not by path) that repeats an id is reported as not found, also exit code 2, without the message that names the ids; the name lookup in `src/superclaude/cli/eval/commands.py` is unchanged.
- Every other finding: out of scope for this run, stays recorded in issue 1703.

Refs IronbellyOrg/IronClaude#1831
Refs IronbellyOrg/IronClaude#1763

Codegraph context
index_state: fresh
checked_at: 2026-12-25T15:59Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1763
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1763
call codegraph only when index_state: fresh, never to widen scope
Dependents of render_junit_xml not in the diff (confirmed by Read of the call site): src/superclaude/cli/eval/reporter.py:151 (to_junit); tests/cli/eval/test_reporter.py:368, tests/cli/eval/test_reporter_contract.py:284.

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
