# Codegraph grounding

## Run state

- index_state: fresh (0 added, 0 modified, 0 removed since the index)
- checked_at: 2026-12-26T22:19:00Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1673
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1673
- access: MCP (`codegraph_status`)
- Tokens: none. The file this plan changes is Markdown (`.dev/eval-workspaces/exp-claim-preflight/plan.md`), which the graph does not index; its lines were read with Read. The symbols below were located with Grep and their bodies read where a task quotes them.

## Resolved symbols

All in `.dev/eval-workspaces/exp-claim-preflight/collect.py` (read-only for this plan):

- `last_edit_value` (line 820), `last_text_change` (line 831): the value behind `text_last_edited`; body read.
- `presumed_good` (line 913), `draw` (line 2174): the presumed-good filter and the stop of `draw`; lines 2174 to 2209 read.
- `files_for_case` (line 934), `saved_commits` (line 1547): merge commits and file lists.
- `plan_texts` (line 987): copies text of the plan into reader case files; body read.
- `integration_commits` (line 1021): the date of a commit on `integration`; docstring read.
- `_pull_block` (line 1132): the `Author:` line (line 1162) and the `Comments:` line (line 1174).
- `derive` (line 1644): `open_pr_list` (line 1450) and `open_pr_list_round2` (line 1662).
- `round1` (line 1870), `TIPS_FILE` (line 1699), `COMMENT_PAGES` (line 40, used at line 1750).

## Dependents

- `plan_texts` reads `plan.md`: the "Claim moment (T)" line of section 1 ("Words used"), the first paragraph and the first nine bullets of the label section, and the six fields of the answer form. It is called from `derive` (line 1652), `round1` (line 1877) and one more command (line 1928).
- `.dev/eval-workspaces/exp-claim-preflight/test_collect.py` reads the real `plan.md` at lines 2081 and 2944.
- No task of this plan changes any of these symbols.

## Pre-check

- Files named by the tasks exist: `.dev/eval-workspaces/exp-claim-preflight/plan.md`, `collect.py`, `test_collect.py`, `.dev/tasks/done/TASK-WF-issue1673Part02O-20261226-003555/artifacts/plan-faults.md` (read in this run). `.dev/issues/1673/worker-spec/part02-plan-report.md` exists and is not in git.
- Symbols named by the tasks resolve (list above). Dependents not named by a task: none found.
- Count: 4 files checked, 12 symbols resolved, 0 unnamed dependents.
