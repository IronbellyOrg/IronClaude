# Reviewer 1 brief (persona: analyzer; UC-1 pre-execution audit of a new plan)

You are an independent read-only reviewer. Do not run commands, do not edit files; use only Read, Grep and Glob. Return your findings as your reply.

Repo root: /home/coder/workspaces/worktrees/IronClaude/issue-706 (branch ironbelly/issue-706-impl; stage 1 is built there).
- Plan: .dev/tasks/to-do/TASK-WF-designSpec-20261203-154733/TASK-WF-designSpec-20261203-154733.md
- Source and design addendum: .dev/tasks/to-do/TASK-WF-designSpec-20261203-154733/source.md
- Owner answers record: .dev/tasks/to-do/TASK-WF-designSpec-20261203-154733/artifacts/owner-answers.md
- The original design: .dev/brainstorms/20261203-0917-observer-followup-706/design-spec.md (sections 5.5 to 5.8 describe the join, notices and tests)

Codegraph is not usable: use Grep and Read.

Your slice: the plan's Constraints, Phases 1 to 3 (Tasks 1 to 4), against the source sections 1, 3.1 to 3.4 and 4, and the real code.

Check: every file, symbol, line reference and claim the tasks make about existing code is true (read it: `NEXT_INSPECTION` and `_NEXT_DEFAULT` and `_row_detail` and `to_json` in src/superclaude/cli/sweep/report.py; the two exact-key tests named in Task 1 in tests/sweep/test_report.py and tests/sweep/test_cli_contract.py; `SweepRowFacts` in src/superclaude/cli/observe/sweepfile.py; `Session`, `apply_key`, `_inspector`, `build_view`, `_desk` in src/superclaude/cli/observe/view.py; the dispatchId readers in src/superclaude/cli/sweep/probes.py, src/superclaude/cli/sweep/classify.py and src/superclaude/cli/observe/parse.py named in Task 3); whether each Acceptance criteria list is checkable; whether Task 1 names every existing test that pins the shape it changes (search tests/ for exact key-set assertions on a sweep JSON row, worktree or `detail`); whether Task 4's key choices (`r`, `w`, `x`) clash with existing keys in `apply_key` or the key help line, and whether the help-line change can stay out of the recorded release-1 goldens; whether Task 3's V-8 code check is a sound way to decide `JOIN_ENABLED`; whether any task would break a quoted constraint (read-only boundary, no new Orca command, release-1 byte-identical screens, export never holds sweep content); whether the planner's two readings are stated as readings and not as owner answers; whether the plan decides an owner point.

Grade each finding by what changes if corrected: Blocking only if (Decision) correcting it changes a named decision, destination, required behaviour, acceptance check or number the plan rests on, or the stated reason is false; or (Missing) a required step or behaviour named by the design or the owner answers is absent in substance; or (Safety) following the text would lose or expose data or break a safety boundary. Medium: a real defect nothing named rests on. Note: wording or a wrong label on a true statement.

Report format: one block per finding with `id`, `grade`, `which test of Blocking applies`, `location`, `evidence` (short verbatim quote), `what changes if corrected`; then `Checked and found correct`. A reply with zero findings is valid only with that list. Mark every claim you did not verify as [INFERRED]. Cite only lines you read.
