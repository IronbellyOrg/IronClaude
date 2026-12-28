# Codegraph grounding

## Run state

index_state: stale (the branch was switched in this session); access: none used; checked_at: 2026-12-27T12:58Z; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1671
graph:stale: Grep and Read only.

## Resolved symbols

- `.dev/eval-workspaces/exp-find-then-disprove/ftd/robustness.py`: `count`, `verdict`, `_read`, `_numbers`, `_value`
- `ftd/catch.py`: `blocking`, `in_place`; `ftd/passrule.py`: `RULE`, `compute`; `ftd/formats.py`: `read_records`; `ftd/grade.py`: `grade_review`; `ftd/disprove.py`: `outcome`, `b_today`
- `check_cases.py`: the form of an entry file

## Dependents

- `_read`, `_numbers`, `_value`: only `count` and `verdict` in `ftd/robustness.py`.
- `count`, `verdict`: `tests/test_counts.py`, `tests/test_verdict.py`.

## Pre-check

Files named by the tasks exist except the ones they create. No dependent of a changed symbol is left unnamed.
