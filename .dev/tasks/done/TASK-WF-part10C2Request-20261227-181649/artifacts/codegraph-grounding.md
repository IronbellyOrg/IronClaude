# Codegraph grounding

## Run state

index_state: fresh
access: mcp
checked_at: 2026-12-27T17:44Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1671
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1671

## Resolved symbols

F is `.dev/eval-workspaces/exp-find-then-disprove/`. All read with Read or cat.

- `F/ftd/calls.py`: `run_step`, `run_call`, `StepResult`, `REASONS`, `call_deps`.
- `F/ftd/formats.py`: `_SHORT_FINDING`, `_ROW`, `_row_rule`, `_CALL`, `write_records`, `validate`.
- `F/ftd/reply.py`: `parse_review`, `parse_find`, `parse_disprove`, `place`, `_FID` (`F\d+\.\d+`). `parse_find` refuses a repeated id; `parse_review` keeps both.
- `F/ftd/arm_a_prompt.py`: `split_task`, `fill`. `F/ftd/find_prompt.py`: `fill`. `F/ftd/numbered_diff.py`: `render`.
- `F/ftd/protect.py`: `signals`, `load_words`. `F/ftd/disprove.py`: `build_prompt`, `check_rulings`, `outcome`, `b_today`.
- `F/ftd/grade.py`: `grade_review`, `file_key`, `_touches`. `F/ftd/catch.py`: `blocking`, `place_match`, `answers`.
- `F/ftd/robustness.py`: `_tokens`, `_largest_calls`, `_check_stored`, `_check_calls`, `_summary`. `F/ftd/result.py`: `_outside_tokens`.

## Dependents

- A repeat row is read by `ftd/robustness.py` (`_check_stored`, `_check_calls`, `_summary`), `ftd/result.py` and `ftd/catch.py`. None of them changes.
- `run_step` has no caller outside tests yet.

## Pre-check
- Named files exist: F/ftd/{calls,formats,reply,arm_a_prompt,find_prompt,numbered_diff,protect,disprove,grade,catch,robustness}.py, F/tests/{test_run_call,test_run_step,test_counts}.py; symbols resolved as listed; no unnamed dependent found.
