<!-- /sc:issue feature template (simple). Copy to <D>/issue-body.md and fill every placeholder in place. Keep every heading. Write "Not known yet" under a heading when the description and the codebase pass give nothing; never invent a fact. The exception is ## Priority, ## Fix approach and ## Test plan: fill them at every depth from the codebase pass, never write "Not known yet" there, and state any assumption in the section (rules in refs/create.md). -->

## Feature Summary

Add visual worktree and local-project progress bars and compact supporting metrics, with the TUI dashboard as the first destination and data reusable by other dashboards.

## Problem Statement

Active work in worktrees needs to be quantified and updated so a project operator can see individual and project-wide progress.

## User Story

As a project operator, I want to see worktree and project progress in a dashboard, so that I can understand active work and its completion.

## Proposed Solution

For work proceeding through spec, workflow and implementation, show the spec stage as stage 1 of 3 when later scope is not yet known, and separately show progress through the spec's own stages. Once a tasklist exists, show completed tasks over total tasks as the completion percentage. During implementation update a status record at the end of every task and ingest it at regular intervals, unless brainstorming finds a more elegant method.

Roll up active worktrees and their known open and completed items into a visual local-project progress bar. Brainstorm which existing dashboard should show the bars, their UI/UX, compact additional written key performance indicators (KPIs), and data storage, updates and centralization, including the value of a central PostgreSQL database. Choose no storage strategy in advance. Use a versioned, declarative, source-agnostic data contract (for example, JSON Schema with a schema version) so other dashboards can ingest the data. Do not depend on report entries or the work report skill.

## Acceptance Criteria

- [ ] The first destination is a TUI dashboard; each active worktree's progress is visually displayed.
- [ ] At spec, show stage 1 of 3 and the progress of its own sub-stages; once a tasklist exists, show completed tasks divided by total tasks.
- [ ] Progress is updated at the end of each implementation task and made available to the dashboard at intervals, or by a more elegant approach selected during brainstorming.
- [ ] A local-project bar shows active worktree count and the known open and completed items across them.
- [ ] Brainstorm the UI/UX and dashboard placement, compact written KPIs, storage and update strategies, and centralization including the PostgreSQL option.
- [ ] The progress data conforms to a versioned, declarative and source-agnostic contract usable by other dashboards, without requiring report entries or the work report skill.

## Out of Scope

Not known yet.

## Components Affected (from `/sc:analyze`)

- `src/superclaude/cli/observe/view.py` — existing observer view model; dashboard choice remains open.
- `src/superclaude/cli/sweep/report.py` — existing sweep Markdown and versioned JSON renderer, a possible source to examine.
- `src/superclaude/skills/sc-implement-protocol/refs/ledger.md` and `.dev/tasks/done/TASK-WF-addTheSharedCode-20261111-193909/progress.md` — task completion ledger grammar and example; the corresponding tasklist is `.dev/tasks/done/TASK-WF-addTheSharedCode-20261111-193909/TASK-WF-addTheSharedCode-20261111-193909.md`.
- `docs/designs/issue-watcher-status-pipelines.md` — watcher Project statuses and stage routing; these are not the same thing as the proposed three-stage progress measure.
- `docs/designs/orchestrator-mode.md` — documentation mentioning #409.

Quick analysis used file search and reads because codegraph and Auggie lookup tools were unavailable; graph readiness was not established.

## Related Issues/PRs

Related, not confirmed duplicates: #409 (TUI dashboard), #706 (observer follow-up), #716 (coordinator features), and #718 (closed; its report-entry items were dropped). #795 and #720 were closed as not planned. This issue must not depend on report entries or the work report skill.

## Priority

Medium: planned feature; assumption: no documented command or gate failure or blocked work is established by the description or quick pass.

## Fix approach

Repo: IronbellyOrg/IronClaude. Base branch: integration.

Commands, in order: `/sc:brainstorm`, `/sc:workflow`, `/sc:implement`, `/sc:pr-submit --monitor 3`.

Steps, in order:

- Step 1: Brainstorm UI/UX and existing dashboard placement using `/sc:brainstorm`, with `/bmad` if installed; no bmad command was found under `/home/coder/.claude/commands`. Compare storage, update and centralization options, including a central PostgreSQL database, and compact KPI candidates; choose nothing in advance. Examine `src/superclaude/cli/observe/view.py` and `src/superclaude/cli/sweep/report.py`.
- Step 2: Plan a versioned, declarative, source-agnostic progress contract and stage/task arithmetic, accounting for `src/superclaude/skills/sc-implement-protocol/refs/ledger.md`, the example tasklist and `docs/designs/issue-watcher-status-pipelines.md`; implement the selected producer and TUI integration, then submit for review.
- Assumption: the brainstorm will determine the dashboard, storage, spec sub-stage source and exact update mechanism; the quick pass does not establish these choices.

## Test plan

- Tests to add or change: schema validation and version compatibility; spec stage 1 of 3 and tasklist completed-over-total arithmetic; per-task updates and dashboard ingestion; project roll-ups including active worktrees and open versus completed items. Assumption: fixture-based tests can exercise the selected data source and UI without requiring a live central database.
- Regression gate: `uv run pytest`, `make lint`, and `make verify-sync`.
- How a reviewer verifies: run the new tests and the regression gate, then inspect the selected TUI with fixture data for spec sub-stage detail, worktree bars, roll-up counts and compact KPIs; all checks must pass and the displayed counts match fixtures.

<!-- sc:issue:create template=issue-feature-simple -->
