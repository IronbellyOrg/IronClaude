---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-issueSummary-20261227-093442
version: "1"
priority: Medium
created_date: "2026-12-27"
---

# Observer: per-session summary, pull request link, named steps and a one-line view (issue 1173)

Source: ./source.md
Goal: `superclaude observe` says in plain words what each session is doing, links its issue and pull request, names its plan steps with their states, and offers a one-line-per-session view.

## Constraints

- Sources of the fields: pull request = the sweep's existing open pull request read, joined to a session by branch name. Summary = sentences assembled from data the sweep already holds (pull request title or issue number, plan task counts and names, the sweep's waiting and class values). Named steps = plan task headings plus ledger states. No session transcript is read for any new field, and no new model call or new GitHub call is added.
- A value without a source shows as `unknown`. It is never guessed or composed from unrelated data.
- The observer keeps reading only the sweep file and its existing inputs. Add no Orca write verb and no new GitHub or repository call to the observer.
- Plan step names and pull request titles are untrusted display text: sanitized, length bounded, shown on screen and in `latest.json`, and left out of the exported `snapshot.json` and text record.
- Older sweep files without the new keys must still read.
- Every state shown by colour also shows as a word, so NO_COLOR and ASCII lose nothing.
- Delivered as one pull request. The phases below are the numbered parts.

## Phase 1: Record the sources

## Task 1: Record where each field comes from, with the owner's approval

In docs/user-guide/observer.md add a section "Where each session field comes from": one row per field (what the task is, what is done, what is left, needs you, issue link, pull request link, step names and states, next step, lifecycle, phase, stuck), its source file or command, and when it is unknown. Record the owner's approval of these sources in ./artifacts/t1-field-sources.md with the approving words exactly as received, the date and who relayed them. State the limits: only open pull requests are listed, a manual `sweep run` reads no pull requests, and sessions sharing one worktree show the same steps.

Covers: REQ-1173001

Acceptance criteria:
- The guide section has one row for every field listed above, and each row names a source or says `unknown`.
- The source decision for each field is recorded with the owner's go: ./artifacts/t1-field-sources.md quotes the approval received for this plan, with date and relayer; without an approval the task is blocked and never filled in by the agent.
- Start state: none, launch path unchanged: src/superclaude/cli/observe/commands.py:468

## Phase 2: Part 1, data published by the sweep

## Task 2: Publish the pull request link on each session row

In src/superclaude/cli/sweep/report.py (`_row_detail`, `to_json`, module docstring) set `detail.links.pull_request` to `{number, url, draft, title, basis}` when exactly one open pull request from the sweep result's pull request list has the session's branch and its origin repo is the one that list was read from. Keep it null when there is none, when there are several, when the branch is unknown, or when the pull request source was not read. `url` is built only for a repo in `LINKABLE_REPOS`, as `issue_link` does. The title is sanitized and cut to 120 characters. The pull request type is `PullRequest` in src/superclaude/cli/sweep/models.py. Keep `detail.summary` unchanged.

Acceptance criteria:
- tests/sweep/test_report.py covers: one matching pull request, none, two on one branch, another repo, unreadable source.
- No new pull request or transcript read is added; src/superclaude/cli/sweep/pr_source.py calls are unchanged.
- No new watched field: tests/sweep/test_watch_contract.py and tests/sweep/test_quiet_publication.py pass, so a title change alone publishes no new watch event.
- Start state: none, launch path unchanged: src/superclaude/cli/observe/commands.py:468

## Task 3: Publish named plan steps with their states

In src/superclaude/contracts/progress.py keep each task heading's title and derive per task a state `done`, `running`, `failed` (ledger blocked or halt) or `open` from the same ledger records `parse_ledger` already reads. Publish them as an optional package field `taskSteps` (list of `{id, name, state}`), at most 40 steps per package with names cut to 80 characters and sanitized where src/superclaude/cli/sweep/probes.py (`_measure_bound`) builds the facts. Add the optional field to src/superclaude/contracts/progress.schema.json without touching required fields or existing enums. In `fit_budget`, drop `taskSteps` before dropping any worktree row. A package whose facts are unknown or in conflict publishes no steps.

Acceptance criteria:
- tests/test_progress.py covers each of the four states, both caps, an unknown package with no steps, the schema validation and the budget order.
- `plan_task_ids` and the parity test with the archive helper's heading pattern still pass; existing `steps` (brainstorm milestones) are unchanged.
- tests/observe/test_progress_view.py passes unchanged.

## Phase 3: Part 2, reading and export safety

## Task 4: Read the new values in the observer

Depends on: Task 2

In src/superclaude/cli/observe/sweepfile.py add to `SweepRowFacts`: pull request number, url, draft flag and title, `waiting_kind` and `retry`. Each is None when the key is absent or has the wrong type. A url that is not an https GitHub pull request address reads as None. Extend src/superclaude/cli/observe/fixtures/sweeps/latest.json with these values.

Acceptance criteria:
- tests/observe/test_sweepfile.py covers present, absent and wrong-type values, and its file size bound test still passes.
- A sweep file written before this change reads with every new value None.

## Task 5: Keep step names and titles out of the export

Depends on: Task 3

In src/superclaude/cli/observe/export.py remove `taskSteps` from the progress document before it is put in the snapshot (copy, do not change the in-memory document). Add no row field to the snapshot or the text record.

Covers: REQ-1173003

Acceptance criteria:
- tests/observe/test_export.py feeds a view with step names, a pull request title and question text, and asserts none of the three appears in the snapshot JSON or the text record.
- tests/observe/test_adapter.py still passes: the set of Orca verbs is unchanged, so no Orca write verb is added; question text stays on screen only.
- tests/observe/test_snapshot_schema.py passes with src/superclaude/cli/observe/snapshot.schema.json unchanged.

## Phase 4: Part 3, screens

## Task 6: Show the summary, pull request link and named steps in the row detail

Depends on: Task 4

In src/superclaude/cli/observe/view.py add to the sweep group of the row detail: "task", "done", "left" and "needs you" lines assembled from the pull request title or issue number, the step names of the matched worktree, and `waiting_kind` and class; replace the `SWEEP_PR_UNKNOWN` line with the pull request number and url when known; list the steps by name with a state word and the theme's existing state roles (`state_running`, `state_settled`, `state_failed`, `state_frozen` in src/superclaude/cli/observe/theme.py), and name the next step (first `open` step after the last `done` or `running` one, in plan order). Match a session to a progress worktree by the folder name of its worktree path; no match or two matches means unknown. The existing progress band, including its retry count, is not changed.

Acceptance criteria:
- tests/observe/test_sweep_items.py covers a session with all sources and one with none, where every new line reads `unknown`.
- Every step shows its state as a word; ASCII output has no non-ASCII character.
- The other lines of the sweep group (`_sweep_group_lines` and the inspector drawing in src/superclaude/cli/observe/render.py) keep their order.

## Task 7: Add the one-line-per-session view

Depends on: Task 6

In src/superclaude/cli/observe/view.py (key handling) and src/superclaude/cli/observe/render.py add a view toggled by the key `v`, listed in the help line: one line per session with `#<issue>`, `PR#<number>`, lifecycle, phase and one state word, coloured by that state. The state is the first that applies: `blocked` (waiting on a person, or a blocked plan task), `stuck` (`retry` is `hung`), `at-pr` (an open pull request is linked), `done` (lifecycle settled), `running` (lifecycle live), else `unknown`. Full links stay in the row detail. Missing values print `unknown`, or `-` where the column is under 9 cells.

Covers: REQ-1173002

Acceptance criteria:
- The summary, PR link, named steps and one-line view render: tests/observe/test_render.py covers each state word and a session with no sources, at 160, 116 and 80 columns, with NO_COLOR and ASCII; no line is wider than the screen.
- Pressing `v` again returns to the previous list; the default screen is unchanged apart from the help line.
- Start state: none, launch path unchanged: src/superclaude/cli/observe/commands.py:468

## Phase 5: Grid coverage and docs

## Task 8: Cover the new displays on the size grid

Depends on: Task 7

Add cases to tests/observe/test_scale_grid.py for the row detail and the one-line view on the existing 5/8/10 by 50/80/100 cells at 160, 116 and 80 columns, with NO_COLOR and ASCII, including sessions with no pull request, no steps, no sweep row, and none of these sources at all.

Covers: REQ-1173002

Acceptance criteria:
- `uv run pytest tests/observe/test_scale_grid.py` passes with the new cases, including a session with none of these sources.
- tests/observe/test_height_budget.py and tests/observe/test_progress_floor.py pass.

## Task 9: Update the guides

Depends on: Task 7

Update docs/user-guide/observer.md (remove these items from the "not built" list, document the fields, the unknown values and the `v` view), docs/developer-guide/sweep-engine.md (the published pull request link and `taskSteps`) and the published row description in docs/user-guide/orchestrator-mode.md.

Acceptance criteria:
- No guide still says the summary, pull request link, named steps or one-line view are not built.
- Each guide states only behaviour that Tasks 2 to 7 deliver.
