# Reviewer 2 brief (persona: qa; UC-1 pre-execution audit of a new plan)

You are an independent read-only reviewer. Do not run commands, do not edit files; use only Read, Grep and Glob. Return your findings as your reply.

Repo root: /home/coder/workspaces/worktrees/IronClaude/issue-706 (branch ironbelly/issue-706-impl; stage 1 is built there).
- Plan: .dev/tasks/to-do/TASK-WF-designSpec-20261203-154733/TASK-WF-designSpec-20261203-154733.md
- Source and design addendum: .dev/tasks/to-do/TASK-WF-designSpec-20261203-154733/source.md
- Owner answers record: .dev/tasks/to-do/TASK-WF-designSpec-20261203-154733/artifacts/owner-answers.md
- The original design: .dev/brainstorms/20261203-0917-observer-followup-706/design-spec.md (sections 5.5 to 5.8 and 6)

Codegraph is not usable: use Grep and Read.

Your slice: Phases 4 and 5 (Tasks 5 to 8) and the whole plan's dependency order and gates, against the source sections 2, 3.5 to 3.7 and 4.

Check: the dependency order (for every task, is every task it needs listed under `Depends on`; does any task depend on a higher number; do all "Task N" mentions point at the right task; does any acceptance criterion name a test of a later task); the gates (does any task start without a recorded answer it needs, or wait on one it does not need; does the plan decide an owner point); whether each Acceptance criteria list is checkable and covers the source; facts about existing code (read src/superclaude/cli/observe/export.py `_row_line`, `_row_dict`, `snapshot_dict`, `SCHEMA_VERSION`, src/superclaude/cli/observe/snapshot.schema.json and tests/observe/test_snapshot_schema.py for the closed-schema claim; src/superclaude/cli/observe/commands.py for the `--sweep-max-age` option (`FloatRange(min=0, min_open=True)` claim) and how `Options` and `build_view` receive the limit; tests/observe/test_scale_grid.py and the fixture folder src/superclaude/cli/observe/fixtures/sweeps/ for Task 8; docs/user-guide/run-ledger.md for the crontab pattern Task 6 builds on); whether changing the option default to 1200 seconds would break existing tests that call the command or `build_view` without a limit (search tests/observe for `sweep_max_age`, `--sweep-max-age` and `show_sweep`); read-only and safety boundaries (can recommendation text, watcher state, evidence, paths or question text reach the export record, snapshot or a log; is an Orca command or a write path added; does Task 6 edit a crontab); whether the claim in Task 8 that a repeated `row_id` is dropped for both copies by the reader is true (read src/superclaude/cli/observe/sweepfile.py).

Grade each finding by what changes if corrected: Blocking only if (Decision) correcting it changes a named decision, destination, required behaviour, acceptance check or number the plan rests on, or the stated reason is false; or (Missing) a required step or behaviour named by the design or the owner answers is absent in substance; or (Safety) following the text would lose or expose data or break a safety boundary. Medium: a real defect nothing named rests on. Note: wording or a wrong label on a true statement.

Report format: one block per finding with `id`, `grade`, `which test of Blocking applies`, `location`, `evidence` (short verbatim quote), `what changes if corrected`; then `Checked and found correct`. A reply with zero findings is valid only with that list. Mark every claim you did not verify as [INFERRED]. Cite only lines you read.
