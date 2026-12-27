## Run state

index_state: stale (pending sync after the branch switch); token graph:stale; lookups use Grep and Read.
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1672

## Resolved symbols

- `testdiff.changed_tests` (.dev/eval-workspaces/exp-proof-checks/testdiff.py:63)
- `common.ROW_KEYS`, `common.write_row`, `common.git_env`, `common.git_show`, `common.load_rule` (common.py:104-160)
- `proof.CHECKS` names `fix_removed.check` (proof.py:23)
- `hook_replay/check.py:210` `_row`, `:274` `run`

## Dependents

- `changed_tests` is also called by `weaker_tests/check.py:204` and `tests/test_testdiff.py`; neither changes.

## Pre-check

2 tasks: named existing files and symbols resolve; the three new files do not exist yet; no unnamed dependent of a changed symbol (nothing existing changes).
