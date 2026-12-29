# Codegraph grounding

## Run state

- index_state: partial (the index reports 2224 unresolved references from an interrupted run); checked 2026-12-28T18:10Z
- worktree_root and projectPath: the issue-1671 worktree; access: mcp
- graph:partial: symbol places below come from Grep and Read, not from caller rows

## Resolved symbols

- `F/ftd/draw.py:14` `BATCHES` (the three slot groups), `F/ftd/draw.py:46` `assign`
- `F/ftd/trim.py:49` `trim`, `F/ftd/candidates.py:76` `diff_text`, `F/ftd/casecheck.py:342` `check_list`
- `F/review_packet.py:35` `build`, `F/tests/test_pilot_cases.py:57` `compile_planted`
- `F/tests/test_batch_cases.py:16` `BATCHES` (batch number to case ids and safety count)

## Dependents

- `F/tests/test_batch_cases.py` reads every batch in its `BATCHES`; adding batch 2 runs the three batch tests twice.
- No product code changes.
