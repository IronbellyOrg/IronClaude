---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-issueSummary-20261227-095646
version: "1"
priority: Medium
created_date: "2026-12-27"
---

# Observer: per-session summary, pull request link, named steps and a one-line view (issue 1173)

Source: ./source.md
Goal: `superclaude observe` says in plain words what each session is doing, links its issue and pull request, names its plan steps with their states, and offers a one-line-per-session view.

## Constraints

- Sources of the fields: pull request = the sweep's existing open pull request read, joined to a session by branch name. Summary = sentences assembled from data the sweep already holds (pull request title or issue number, plan task counts and step names, the sweep's waiting and class values). Named steps = plan task headings plus ledger states. No session transcript is read for any new field, and no new model call or new GitHub call is added.
- A value without a source shows as `unknown`. It is never guessed or composed from unrelated data.
- The observer keeps reading only the sweep file and its existing inputs. Add no Orca write verb and no new GitHub or repository call to the observer.
- Plan step names and pull request titles are untrusted display text: sanitized, length bounded, shown on screen and in `latest.json`, and left out of the exported `snapshot.json` and text record.
- Older sweep files without the new keys must still read.
- Every state shown by colour also shows as a word, so NO_COLOR and ASCII lose nothing.
- Delivered as one pull request. The phases below are the numbered parts.

## Phase 1: Record the sources

## Task 1: Record where each field comes from, with the owner's approval

In docs/user-guide/observer.md add a section "Where each session field comes from": one row per field (what the task is, what is done, what is left, needs you, issue link, pull request link, step names and states, next step, lifecycle, phase, stuck), its source file or command, and when it is unknown. Phase is the `phase` of the matched progress package. Record the owner's approval of these sources in ./artifacts/t1-field-sources.md with the approving words exactly as received, the date and who relayed them. State the limits: only open pull requests are listed, a manual `sweep run` reads no pull requests, and sessions sharing one worktree show the same steps.

Covers: REQ-1173001

Acceptance criteria:
- The guide section has one row for every field listed above, and each row names a source or says `unknown`.
- The source decision for each field is recorded with the owner's go: ./artifacts/t1-field-sources.md quotes the approval received for this plan, with date and relayer; without an approval the task is blocked and never filled in by the agent.
- Start state: none, launch path unchanged: src/superclaude/cli/observe/commands.py:468

## Phase 2: Part 1, data published by the sweep

## Task 2: Publish the pull request link on each session row

In src/superclaude/cli/sweep/report.py (`_row_detail`, `to_json`, module docstring) set `detail.links.pull_request` to `{number, url, draft, title, basis}` when exactly one open pull request from the sweep result's pull request list has the session's branch and the session's origin repo is in `LINKABLE_REPOS`. Keep it null when there is none, when there are several, when the branch is unknown, or when the pull request source was not read. Build `url` as `issue_link` does. The title is sanitized and cut to 120 characters. The pull request type is `PullRequest` in src/superclaude/cli/sweep/models.py. Keep `detail.summary` unchanged. Update the pinned row shape in tests/sweep/test_cli_contract.py, which pins `links.pull_request` as always null (M3).

Acceptance criteria:
- tests/sweep/test_report.py covers: one matching pull request, none, two on one branch, another repo, unreadable source.
- No new pull request or transcript read is added; src/superclaude/cli/sweep/pr_source.py calls are unchanged, and the import limits in tests/sweep/test_classify.py still pass.
- No new watched field: tests/sweep/test_watch_contract.py and tests/sweep/test_quiet_publication.py pass, so a title change alone publishes no new watch event.
- Start state: none, launch path unchanged: src/superclaude/cli/observe/commands.py:468

## Task 3: Publish named plan steps with their states

In src/superclaude/contracts/progress.py keep each task heading's title and derive per task a state `done`, `running`, `failed` (ledger blocked or halt) or `open` from the same ledger records `parse_ledger` already reads. Publish them as an optional package field `taskSteps` (list of `{id, name, state}`), at most 40 steps per package, names cut to 80 characters. src/superclaude/cli/sweep/probes.py may not import report.py, so sanitize the names in src/superclaude/cli/sweep/report.py `_progress_facts`, where the worktree key and label are already sanitized. Add the optional field to src/superclaude/contracts/progress.schema.json without touching required fields or existing enums. The progress reader in progress.py drops package fields it does not know: keep `taskSteps` readable to consumers of the parsed document. In `fit_budget`, drop `taskSteps` before dropping any worktree row. A package whose facts are unknown or in conflict publishes no steps.

Acceptance criteria:
- tests/test_progress.py covers each of the four states, both caps, sanitized names, an unknown package with no steps, the schema validation and the budget order.
- `plan_task_ids` and the parity test with the archive helper's heading pattern still pass; existing `steps` (brainstorm milestones) are unchanged.
- tests/observe/test_progress_view.py passes unchanged.

## Phase 3: Part 2, reading and export safety

## Task 4: Read the new values in the observer

Depends on: Task 3

In src/superclaude/cli/observe/sweepfile.py add to `SweepRowFacts`: pull request number, url, draft flag and title (the four new values Task 2 publishes), and `waiting_kind` and `retry`, which sweep files already carry. Each is None when the key is absent or has the wrong type. A url that is not an https GitHub pull request address reads as None. Read `taskSteps` from the progress data the reader already holds, sanitizing each name again. Extend src/superclaude/cli/observe/fixtures/sweeps/latest.json with these values.

Acceptance criteria:
- tests/observe/test_sweepfile.py covers present, absent and wrong-type values, and its file size bound test still passes.
- A sweep file written before this change reads with all four pull request values None and no steps; its existing `waiting_kind` and `retry` values are read as written.

## Task 5: Keep step names and titles out of the export

Depends on: Task 3, Task 4

In src/superclaude/cli/observe/export.py remove `taskSteps` from the progress document before it is put in the snapshot (copy, do not change the in-memory document). Correct the comment there and the sentence in docs/user-guide/observer.md that say the progress document is exported unchanged. Add no row field to the snapshot or the text record.

Covers: REQ-1173003

Acceptance criteria:
- tests/observe/test_export.py feeds a view with step names, a pull request title and question text, and asserts none of the three appears in the snapshot JSON or the text record.
- tests/observe/test_adapter.py still passes: the set of Orca verbs is unchanged, so no Orca write verb is added; question text stays on screen only.
- tests/observe/test_snapshot_schema.py passes with src/superclaude/cli/observe/snapshot.schema.json unchanged.

## Phase 4: Part 3, screens

## Task 6: Show the summary, pull request link and named steps in the row detail

Depends on: Task 4

In src/superclaude/cli/observe/view.py add to the sweep group of the row detail: "task" (pull request title, else the issue number), "done" and "left" (from the package's `tasks` counts, with step names; when the 40 step cap hides tasks, say how many more), and "needs you" (from `waiting_kind` and class). Replace the `SWEEP_PR_UNKNOWN` line with the pull request number and url when known. List the steps by name with a state word and the theme's existing state roles (`state_running`, `state_settled`, `state_failed`, `state_frozen` in src/superclaude/cli/observe/theme.py), and name the next step (first `open` step after the last `done` or `running` one, in plan order); when the 40 step cap hides it, show `unknown` with the number of hidden tasks (M1). Match a session to a progress worktree by the folder name of its worktree path; no match or two matches means unknown. When that worktree has several packages, list each package's steps under its package key. Read every progress value (done, left, steps, next step) only through `progress_for_view` in the same file: when it returns no object they are `unknown`, and when the band would mark the data stale (`_progress_band`) mark them `stale` (M2). In src/superclaude/cli/observe/render.py remove the `retries N` part of the progress band, since the issue asks for named steps instead of a retry count.

Covers: REQ-1173002

Acceptance criteria:
- tests/observe/test_sweep_items.py covers a session with all sources, one with two packages, one with more than 40 tasks, and one with none, where every new line reads `unknown`.
- Every step shows its state as a word; ASCII output has no non-ASCII character.
- The band shows no retry count; tests/observe/test_progress_render.py, tests/observe/test_progress_screen.py and the files under tests/observe/golden_progress/ are updated for that change only, and the pinned sweep line count in tests/observe/test_sweep_join.py is updated.

## Task 7: Add the one-line-per-session view

Depends on: Task 6

In src/superclaude/cli/observe/view.py (key handling) and src/superclaude/cli/observe/render.py add a view toggled by the unused key `v`, listed in the help line: one line per session with `#<issue>`, `PR#<number>`, lifecycle, phase (the matched package's `phase`, `unknown` when none or several differ) and one state word, coloured by that state. The state is the first that applies: `blocked` (waiting on a person, a blocked plan task, or a `failed` or `stopped` Orca outcome on the observer row itself, not the sweep's `result`), `stuck` (`retry` is the hung value or the helper-hung value defined in src/superclaude/cli/sweep/models.py), `at-pr` (an open pull request is linked), `done` (lifecycle `settled` with a succeeded or partial result), `running` (lifecycle `running`), else `unknown`. Read the phase and the blocked plan task through `progress_for_view` with the same stale mark as Task 6 (M2). Numbers stand for the links here because two full addresses do not fit 80 columns; the full addresses are in the row detail. Missing values print `unknown`, or `-` where the column is under 9 cells. To read that Orca outcome, add the read-only `--full` flag to `WORKER_LIST_TEMPLATE` in src/superclaude/cli/observe/adapter.py, adjust the fixed 5-item template checks there to match, update the pinned command tests in tests/observe/, and leave src/superclaude/cli/observe/parse.py unchanged.

Covers: REQ-1173002

Acceptance criteria:
- The summary, PR link, named steps and one-line view render: tests/observe/test_render.py covers each state word and a session with no sources, at 160, 116 and 80 columns, with NO_COLOR and ASCII; no line is wider than the screen. Its test data uses the sweep's real lifecycle words.
- Pressing `v` again returns to the previous list. The default screen changes only in the help line; the pinned text in tests/observe/test_linkoff_screen_reference.py, golden_release1_surface.json, golden_questions_linkoff.json and the golden_progress/ files is updated for it, and the 80 column help line stays on one line (shorten other help words if needed).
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

Update docs/user-guide/observer.md (remove these items from the "not built" list, document the fields, the unknown values, the state order and the `v` view, and remove the band's retry count), docs/developer-guide/sweep-engine.md (the published pull request link and `taskSteps`) and the published row description in docs/user-guide/orchestrator-mode.md.

Acceptance criteria:
- No guide still says the summary, pull request link, named steps or one-line view are not built.
- Each guide states only behaviour that Tasks 2 to 7 deliver.
