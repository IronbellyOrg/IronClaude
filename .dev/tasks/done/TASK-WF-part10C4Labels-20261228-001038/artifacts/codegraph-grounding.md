## Run state

index_state: stale (the status check listed pending files, indexing in progress); access: mcp; checked_at: 2026-12-28T00:04Z; worktree_root and projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1671; token: graph:stale. Every lookup below used Grep and Read.

## Resolved symbols

Under `.dev/eval-workspaces/exp-find-then-disprove/`:
- `ftd/robustness.py`: `_summary` (line 142, asks every label the scorer needs), `_largest_calls` (130), `NoVerdict` (21).
- `ftd/catch.py`: `blocking`, `in_place`, `answer_key` (42), `answers` (47).
- `ftd/rows.py`: `private_text` (53), `_save` (private finding texts), `claim_sha256` in `short_finding` (58).
- `ftd/run.py`: `load_cases`, `results_folder`, `private_folder`, `Refused`.
- `ftd/casecheck.py`: `hash_rule`, `load_case`, `secret_lines` (158).
- `ftd/formats.py`: `read_records`, `write_records`, `ftd-label/1` (line 296), case `defect.wrong_result`.
- `ftd/score.py`, `score_study.py`: read the label records; not changed.

## Dependents

No existing symbol is changed. New callers of `robustness._summary`, `catch.answer_key`, `run.load_cases` and `casecheck.secret_lines` are added.

## Pre-check

