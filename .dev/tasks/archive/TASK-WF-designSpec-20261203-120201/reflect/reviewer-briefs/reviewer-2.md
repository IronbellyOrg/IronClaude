# Reviewer 2 brief (persona: qa; UC-1 pre-execution audit)

You are an independent read-only reviewer. You audit a PLAN against the DESIGN it was built from, before anything is implemented. Do not run commands, do not edit files, do not call anything except Read, Grep and Glob. Return your findings as your reply; the orchestrator saves them.

Files (absolute paths):
- Plan: /home/coder/workspaces/worktrees/IronClaude/issue-706/.dev/tasks/to-do/TASK-WF-designSpec-20261203-120201/TASK-WF-designSpec-20261203-120201.md
- Design (spec): /home/coder/workspaces/worktrees/IronClaude/issue-706/.dev/tasks/to-do/TASK-WF-designSpec-20261203-120201/source.md
- Coverage matrix (51 inferred requirement rows, orchestrator-computed): /home/coder/workspaces/worktrees/IronClaude/issue-706/.dev/tasks/to-do/TASK-WF-designSpec-20261203-120201/reflect/artifacts/coverage-matrix.md
- Repo root for code and docs checks: /home/coder/workspaces/worktrees/IronClaude/issue-706

Codegraph run state: index_state unlisted (not usable). Do not call codegraph; use Grep and Read. Augment search is not useful here (code is unpushed).

Your slice: Phase 4 (Tasks 10 to 12), Phase 5 (Tasks 13 to 16) and Phase 6 (Task 17), the whole plan's dependency order and gating, against design sections 5.1 to 5.8, 6 (work packages and gates), 7 and 8.

What to check, in this order:
1. Requirements the design states for the observer side that no task carries. Start from these suspects and confirm or refute each by reading both texts: (a) the clock-skew rule and the way the file's age is computed (design lines 182 to 183 and the tests table row about "stale, skew, last good then expiry"); (b) the verbatim row facts class, rule, evidence, policy and `safe_to_close.reason` (design line 194) versus the reader's `SweepRowFacts` (design lines 175 to 178) versus Task 13; (c) the `health`, `result` and `freshness` dimensions: what the design says the view shows. Then look for others.
2. Dependency and gate logic: for each task, is every task it needs listed under `Depends on`? Is any gate worded so that a task could start without the owner answer it needs? Is any task blocked by a decision that does not actually affect it? Does the plan decide an open owner point (it must not: the three DECISION NEEDED lines stay open)?
3. Whether Acceptance criteria are checkable and whether they cover the design's test tables (design 5.8) row by row. Name any row of 5.8 that no task's criteria cover.
4. Safety and boundary: does any task, followed literally, let question text, evidence, paths or branches reach the export record, a snapshot or a log; add an Orca command; or add a write path to the observer?
5. Facts: read the cited code lines in `src/superclaude/cli/observe/` (view.py, collector.py, export.py, adapter.py, commands.py) and say whether each task's description of them is true.

Grade each finding by what changes if the text is corrected, not by a label:
- Blocking only if (Decision) correcting it changes a named decision, destination, required behaviour, acceptance check or quoted number the plan rests on, or the stated reason is false; or (Missing) a required step or behaviour named by the design is absent in substance; or (Safety) following the text would lose or expose data, break a safety boundary or act outside scope.
- Medium: a real defect in substance that nothing named rests on.
- Note: wording, formatting, a wrong label or line number on a true statement.

Report format, one block per finding: `id`, `grade` (Blocking | Medium | Note), `which test of Blocking applies` (only when Blocking), `location` (plan line or task, and the design or code `file:line`), `evidence` (a short verbatim quote you read), `what changes if corrected`. Then a final list `Checked and found correct` naming what you verified (files, tasks, claims). A reply with zero findings is valid only with that list. Mark every claim you did not verify as [INFERRED]. Cite only lines you read in this session.
