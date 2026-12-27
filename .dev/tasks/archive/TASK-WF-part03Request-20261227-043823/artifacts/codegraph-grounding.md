# Code grounding

## Run state

- index_state: stale (the status call could not measure changes since the index)
- access: mcp
- checked_at: 2026-12-27T04:38:49Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1671
- token: graph:stale (no graph lookup after the status call; Grep, Glob and Read were used)

## Resolved symbols

All paths under `.dev/eval-workspaces/exp-find-then-disprove/` unless written from the repository root. Read at commit a330ee715190e7b6bed40dbc03c5730570485bee.

- `ftd/reply.py`: `parse_review`, `_clean`, `_values`, `_record`, `_KEY` (the key names, `safety` not among them), `place`, `Review`
- `ftd/grade.py`: `grade_review`, `_grade`, `_touches` (holds the a/ and b/ path lookup), `_forbidden`
- `ftd/arm_a_prompt.py`: `split_task`, `fill`, `PromptError`
- `ftd/numbered_diff.py`: `render`
- `ftd/difflines.py`: `walk` (yields line, new-side path, new line number, mark), `read_diff`, `Lines`
- `ftd/formats.py`: `_FINDING` with optional `safety_tag`, `signals`, `disprove_outcome`
- `prompts/arm_a.txt`: the four questions and the anchor rule
- `src/superclaude/cli/review/safety_route.py`: `scan_text`, `VOCABULARY`, `SUPERSEDED_PREFIX`

## Dependents

- `reply._values` and `reply._record`: used by `parse_review` only; its tests are `tests/test_reply.py`.
- `grade._touches`: used by `grade._grade` only; its tests are `tests/test_grade.py`.
- `tests/test_arm_a_purity.py` reads the source of four part 02 modules and names no new file.

## Pre-check
