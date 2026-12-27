d87234b9308b9fdc058dda7ac7cd827da197a488
Review one task for spec compliance.

Task brief: task T3; AC ids T3.AC1.. number the Acceptance criteria bullets in order
## Task 3: Write the statement outcomes for the pull request and run the checks

Depends on: Task 1
Depends on: Task 2

Write `./artifacts/pr-description.md`, the text the pull request description is built from. It holds one line for each of the 27 statements of the issue's Findings list: the eight already settled by pull request 2035 (C-0704, C-0707, C-0708, C-0004, C-1163, C-0737 fixed there; C-0992 and C-1002 not a defect); for part 2, C-0741, C-0742, C-0743, C-0744, C-0745 and C-0746 as fixed, C-0740 as not a defect since pull request 1993, and C-1221, C-1222 and C-0870 as `open: removal waits for the owner's decision that the old execution engine is retired` (K1); for the other nine, `known note: planned in part 3` or `part 4` as Constraints say. Each fixed line names the commit that holds the fix; this part's say `commit: pending` until that commit exists, and its id replaces the marker before the text goes into the pull request (F1). Each not-a-defect line names the file and line that shows it and the commit that line is read at; for C-0740 that is `src/superclaude/execution/__init__.py:14` at the commit before Task 1 (F1). C-0992 and C-1002 instead quote their own statement as the evidence: "No forbidden src/superclaude read or run instruction found in the refs that were checked" and "No secrets were found" (R1:N1). It also states that this part removes, moves or merges no file (K1), and holds the line `Refs IronbellyOrg/IronClaude#1776` and one line for each changed file outside the source's allowed list with the reason. The pull request itself is opened later with `/sc:pr-submit --monitor 3` against `IronbellyOrg/IronClaude`, base `integration`, not by this task.

Covers: REQ-1776001, REQ-1776003, REQ-1776004, REQ-1776005, REQ-1776006

Acceptance criteria:
- The artifact holds exactly 27 statement lines, one per C-number: 8 settled in pull request 2035, 6 fixed in this part, 1 not a defect, 3 open awaiting the owner, 9 known notes naming part 3 or 4 (K1).
- The artifact states that this part removes, moves or merges no file (K1).
- Each fixed line has a commit id (`commit: pending` for this part's), and each not-a-defect line has a file, line and the commit read at (F1), except C-0992 and C-1002, which quote their statement (R1:N1).
- It names issue 1776 on exactly one line, with `Refs`, and names `/sc:pr-submit --monitor 3` against `IronbellyOrg/IronClaude` as the way the pull request is opened.
- `uv run python -c 'import superclaude; print(superclaude.__version__)'` prints the version of `pyproject.toml`.
- `uv run pytest tests/unit tests/integration tests/swarm -q`, `make lint` and `make sync-dev && make verify-sync` pass; `git status --short` lists, outside `.dev/`, only the files named by these tasks (M2).
Global constraints: ## Constraints

- The work is split into numbered parts inside issue 1776, one pull request per part, no sub-issues and no follow-up issues. This plan is part 2 only. Part 1 merged as pull request 2035.
- Part 2: statements C-1221, C-1222, C-0744, C-0745, C-0746, C-0740, C-0741, C-0742, C-0743, C-0870. C-1221, C-1222 and C-0870 stay open: removal waits for the owner's decision that the old execution engine is retired (K1). Part 3: the remaining `pm_agent/` faults and the string arguments in `tests/unit/test_reflexion.py` (C-0756, C-0757, C-0758, C-0871, C-0873). Part 4: `contracts/` and `tools/arch_lint.py` (C-0738, C-0739, C-0846, C-0847).
- The pull request names issue 1776 with `Refs`, not `Fixes`, because parts 3 and 4 are still open after it merges.
- `superclaude.execution.parallel` keeps its module path and the names `ParallelExecutor`, `Task`, `ExecutionPlan` and `should_parallelize`: `src/superclaude/cli/swarm/dispatch.py` and tests under `tests/swarm/` use them.
- No file is deleted, no public name is removed, no document is edited and `CHANGELOG.md` is not touched (K1).
- Do not run `make test`; the hosted checks are the full gate. Run the commands named in each task.
- A file outside the source's allowed list may change only when the task records the file and the reason in one line.
Start sha: d87234b9308b9fdc058dda7ac7cd827da197a488
Diff against the start snapshot: 
diff --git a/.dev/tasks/to-do/TASK-WF-issueSummary-20261227-183824/artifacts/pr-description.md b/.dev/tasks/to-do/TASK-WF-issueSummary-20261227-183824/artifacts/pr-description.md
new file mode 100644
index 0000000000..a7e697c695
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-issueSummary-20261227-183824/artifacts/pr-description.md
@@ -0,0 +1,66 @@
+## Summary
+
+Part 2 of 4 of the audit clean-up of the small Python packages: the `superclaude.execution` package.
+
+- **Task runner:** a task whose dependency failed is skipped instead of run; duplicate and unknown task ids get their own error instead of "Circular dependency detected"; a zero run time no longer divides by zero.
+- **Behaviour change:** `intelligent_execute` counts a returned `None` as success and records the real error message of a failed operation.
+- The self-correction memory file is replaced in one step and keeps its permissions; a damaged one is kept under a new name instead of crashing the error handler.
+- Reflection shows the stored error message of similar past failures, and the two engine getters follow a new repository path.
+
+This part removes, moves or merges no file. Removing `reflection.py` and `self_correction.py` waits for the owner.
+
+Refs IronbellyOrg/IronClaude#1776
+
+## Findings, one line each
+
+Part 1 (pull request 2035):
+
+- C-0704: fixed (89f860c99b)
+- C-0707: fixed (89f860c99b)
+- C-0708: fixed (89f860c99b)
+- C-0004: fixed (89f860c99b)
+- C-1163: fixed (89f860c99b)
+- C-0737: fixed (89f860c99b)
+- C-0992: not a defect; the statement itself reads "No forbidden src/superclaude read or run instruction found in the refs that were checked"
+- C-1002: not a defect; the statement itself reads "No secrets were found"
+
+Part 2 (this pull request):
+
+- C-1221: open: removal waits for the owner's decision that the old execution engine is retired
+- C-1222: open: removal waits for the owner's decision that the old execution engine is retired
+- C-0870: open: removal waits for the owner's decision that the old execution engine is retired
+- C-0740: not a defect since pull request 1993; `src/superclaude/execution/__init__.py:14` at 38aa6cdf41 passes `current_branch`
+- C-0741: fixed (commit: pending)
+- C-0742: fixed (commit: pending)
+- C-0743: fixed (commit: pending)
+- C-0744: fixed (commit: pending)
+- C-0745: fixed (commit: pending)
+- C-0746: fixed (commit: pending)
+
+Part 3 (the rest of `pm_agent/`):
+
+- C-0756: known note: planned in part 3
+- C-0757: known note: planned in part 3
+- C-0758: known note: planned in part 3
+- C-0871: known note: planned in part 3
+- C-0873: known note: planned in part 3
+
+Part 4 (`contracts/` and `tools/arch_lint.py`):
+
+- C-0738: known note: planned in part 4
+- C-0739: known note: planned in part 4
+- C-0846: known note: planned in part 4
+- C-0847: known note: planned in part 4
+
+## Known notes
+
+- `safe_execute` still returns `None` when its one operation raises (unchanged behaviour).
+- A hand-edited memory entry without `recurrence_count` still raises `KeyError`.
+- When no memory file exists, reading the default permissions changes the process umask for an instant.
+- The issue allows the outcomes "fixed", "not a defect" or "follow-up issue". The three "open" lines and the nine "known note" lines are a departure: no follow-up issues are filed.
+
+## Checks
+
+- `tests/unit/test_execution_engines.py` is inside the issue's allowed paths (`tests/unit/**`) but not on the per-file list made when the issue was claimed: it holds the regression tests for the two modules that stay.
+
+The pull request is opened with `/sc:pr-submit --monitor 3` against `IronbellyOrg/IronClaude`.

checkout root: /home/coder/workspaces/worktrees/IronClaude/issue-1776
Codegraph context
index_state: fresh; worktree_root and projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1776; call codegraph only when index_state: fresh, never to widen scope

Delta diff from the previous reviewed tree (empty on the first review): diff --git a/.dev/tasks/to-do/TASK-WF-issueSummary-20261227-183824/artifacts/pr-description.md b/.dev/tasks/to-do/TASK-WF-issueSummary-20261227-183824/artifacts/pr-description.md
index b6106b9738..a7e697c695 100644
--- a/.dev/tasks/to-do/TASK-WF-issueSummary-20261227-183824/artifacts/pr-description.md
+++ b/.dev/tasks/to-do/TASK-WF-issueSummary-20261227-183824/artifacts/pr-description.md
@@ -57,10 +57,10 @@ Part 4 (`contracts/` and `tools/arch_lint.py`):
 - `safe_execute` still returns `None` when its one operation raises (unchanged behaviour).
 - A hand-edited memory entry without `recurrence_count` still raises `KeyError`.
 - When no memory file exists, reading the default permissions changes the process umask for an instant.
-- The issue allows the outcomes "fixed", "not a defect" or "follow-up issue". The three "open" lines are a departure: no follow-up issues are filed.
+- The issue allows the outcomes "fixed", "not a defect" or "follow-up issue". The three "open" lines and the nine "known note" lines are a departure: no follow-up issues are filed.
 
 ## Checks
 
-- `tests/unit/test_execution_engines.py` is outside the issue's allowed list: it holds the regression tests for the two modules that stay.
+- `tests/unit/test_execution_engines.py` is inside the issue's allowed paths (`tests/unit/**`) but not on the per-file list made when the issue was claimed: it holds the regression tests for the two modules that stay.
 
 The pull request is opened with `/sc:pr-submit --monitor 3` against `IronbellyOrg/IronClaude`.
Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B2 ac=scope at=artifacts/pr-description.md:64 anchor=.dev/issues/1776/issue.json:1 chk=n,y,n,n family=allowed-list-claim fix=name the claim-time list, not the issue list first=A1 origin=new: the issue allows tests/unit/**, so the file is not outside the issue allowed list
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
