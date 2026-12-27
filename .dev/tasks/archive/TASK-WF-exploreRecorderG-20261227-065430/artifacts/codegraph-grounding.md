## Run state

index_state: stale (not relied on; the eval workspace under .dev/ is read with Grep and Read)
access: floor
checked_at: 2026-12-27T06:31:32Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1666
token: graph:stale

## Resolved symbols

- `.dev/eval-workspaces/exp-cost-recording/expcost/sessions.py`: `replies` (line 84), `merge_replies` (113), `running_totals` (135), `records` (38), `helper_files` (469)
- `.dev/eval-workspaces/exp-cost-recording/expcost/record.py`: `_totals_check` (184), `_by_requested` (175), `rows` (208)
- `.dev/eval-workspaces/exp-cost-recording/expcost/survey.py`: `session_paths` (26), `helper_paths` (20)
- `.dev/eval-workspaces/exp-cost-recording/expcost/realcheck.py`: `packages` (28), `candidates` (34)

## Dependents

No task changes an existing symbol. A new module reads `sessions`, `record` and `survey`.

## Pre-check

Checked with Grep/Read: all named files exist except the two new ones (explore.py, test_explore.py); named symbols resolve (sessions.replies, merge_replies, running_totals, records, helper_files, record_lines; record._by_requested; survey.session_paths; tests/builders.py). No listed dependent: no existing symbol changes.
