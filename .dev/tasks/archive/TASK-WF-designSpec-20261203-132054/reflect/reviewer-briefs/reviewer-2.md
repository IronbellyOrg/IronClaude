# Reviewer 2 brief (persona: qa; UC-1 pre-execution re-audit, third review)

You are an independent read-only reviewer. Do not run commands, do not edit files; use only Read, Grep and Glob. Return your findings as your reply; the orchestrator saves them.

Files (repo root /home/coder/workspaces/worktrees/IronClaude/issue-706):
- New plan: .dev/tasks/to-do/TASK-WF-designSpec-20261203-132054/TASK-WF-designSpec-20261203-132054.md
- Design plus final "Revision 1" and "Revision 2" sections: .dev/tasks/to-do/TASK-WF-designSpec-20261203-132054/source.md (lines 1 to 260 are the design; the sections after line 260 list the findings of the first and second reviews)
- Second review's merged findings (what was wrong with the second plan): .dev/tasks/archive/TASK-WF-designSpec-20261203-123603/reflect/adversarial/merged-output.md
- Coverage matrix (71 inferred requirement rows): .dev/tasks/to-do/TASK-WF-designSpec-20261203-132054/reflect/artifacts/coverage-matrix.md

Codegraph is not usable (index unlisted): use Grep and Read.

Your slice: Phase 4 (Tasks 10 to 12), Phase 5 (Tasks 13 to 17), Phase 6 (Task 18), the whole plan's dependency order and gates, against design sections 5.1 to 5.8, 6, 7 and 8.

Do two things.
First, re-review the prior findings in your slice. For each of M2-02, M2-03, M2-04, M2-05, M2-06 decide `resolved`, `open` or `regressed` by comparing the defect described in the merged findings with the new text; also check that the Medium and Note ones the plan claims to fix (M2-07, M2-08, M2-09, M2-10, M2-12, M2-13, M2-14, M2-15, M2-16, M2-17, M2-18, M2-20) are fixed, and whether the two review comments of pull request 1137 that were open at merge (the `_meta` pointer of Task 15 and the acceptance check for the Q6 gate of Task 15) are fixed.
Second, audit fresh: the dependency order (for every task, is every task it needs listed under `Depends on`; does any task depend on a higher number; do all the "Task N" mentions in the text point at the right task); the gates (is any task startable without a decision it needs; does any task wait on a decision it does not need; does the plan decide an owner point, which it must not); whether each Acceptance criteria list is checkable and covers design 5.8 row by row; whether any acceptance criterion names a test of a later task; read-only and safety boundaries (can question text, evidence, paths or branches reach the export record, snapshot or a log; is an Orca command or a write path added); and facts: read the cited code in `src/superclaude/cli/observe/` (view.py, collector.py, export.py, adapter.py, commands.py) and say whether each task's description is true, including whether `screen_header2` exists near `view.py` line 374 as Task 15 says.

Grade each finding by what changes if corrected: Blocking only if (Decision) correcting it changes a named decision, destination, required behaviour, acceptance check or number the plan rests on, or the stated reason is false; or (Missing) a required step or behaviour named by the design is absent in substance; or (Safety) following the text would lose or expose data or break a safety boundary. Medium: a real defect nothing named rests on. Note: wording or a wrong label on a true statement.

Report format: first a table `prior finding | resolved/open/regressed | evidence`; then one block per new finding with `id`, `grade`, `which test of Blocking applies`, `location`, `evidence` (short verbatim quote), `what changes if corrected`; then `Checked and found correct` listing what you verified. A reply with zero new findings is valid only with that list. Mark every claim you did not verify as [INFERRED]. Cite only lines you read in this session.
