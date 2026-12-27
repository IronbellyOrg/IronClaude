# Codegraph grounding

## Run state

- index_state: fresh (0 added, 0 modified, 0 removed since the index)
- access: mcp
- checked_at: 2026-12-27T03:58:40Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1673
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1673
- tokens: none

## Resolved symbols

All in `.dev/eval-workspaces/exp-claim-preflight/collect.py`, each range read with Read:

- `_USED_KINDS` (lines 347 to 357): holds `blocked_by_added` and `blocked_by_removed`.
- `_event_fields` (lines 360 to 397): line 388 `"blocker": get("blocking_issue", "number")`, line 389 `"blocker_repo": repo_of("blocking_issue")`. The inner `repo_of` (lines 372 to 381) takes `repository.full_name`, else the tail of `repository_url`.
- `_event` (lines 400 to 430): lines 422 to 424 need `blocker` and `blocker_repo` for the two kinds and raise `ReplyFieldMissing` otherwise.
- `_event_line` (lines 1079 to 1095): line 1094 shows `blocker`.
- `round1` (lines 1872 to 1897): a run with an existing `raw/collection.json` is a rerun that keeps the date and the claim list.
- `main` (line 2259).

In `.dev/eval-workspaces/exp-claim-preflight/test_collect.py`:

- helper `link` (lines 701 to 703): builds the event with `blocking_issue=`.
- `test_t2_blocker_named_only_by_its_repository_address_counts` (lines 1217 to 1223): builds the event with `blocking_issue=` and a `repository_url`.
- `test_t2_timeline_event_that_lacks_a_needed_field_is_a_failed_read` (lines 687 to 694).

## Dependents

`codegraph_callers` of `_event_fields`: `_event` (line 400), `_pull_block` (line 1134, call site at line 1171 confirmed by Read), `_timeline_block` (line 1098, by callback; it passes the fields to `_event_line`). Grep of `blocking_issue` in the experiment folder: `collect.py` lines 388 and 389, `test_collect.py` lines 703 and 1220, and no line of `plan.md`. Users of the built event's `number` and `repo` for the two kinds: `collect.py` lines 676 to 682 and 1377 to 1379 (confirmed by Grep); they read the event, not the key, and need no change.

## Pre-check

Run 2026-12-27 after the gate passed (6 tasks, 5 phases). Simple plan: no (`remediate.py complexity`).

- Files named by tasks: `plan.md`, `collect.py`, `test_collect.py` of the experiment folder exist; `raw/collection.json`, `cases.jsonl`, `raw.sha256` exist (untracked or ignored).
- Symbols named by tasks resolve at the lines given under Resolved symbols (Read in this run): `_event_fields` 360, `_event` 400, `_event_line` 1079, `_timeline_block` 1098, `_pull_block` 1134, `round1` 1872, `main` 2259; test helper `link` 701, test at 1217.
- Dependents of `_event_fields` that no task names: none. All three callers are named in Task 1.
- Commands named by tasks exist in `main`: `round1`, `check-counts`, `check-sample`.

Count: 0 missing files, 0 unresolved symbols, 0 unnamed dependents.
