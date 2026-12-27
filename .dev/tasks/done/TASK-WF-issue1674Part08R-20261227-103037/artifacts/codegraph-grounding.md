# Codegraph grounding

## Run state

- checked_at: 2026-12-27T10:30Z
- index_state: stale (status could not measure changes; files pending sync)
- worktree_root and projectPath: the issue-1674 worktree
- token: graph:stale. Every lookup below used Grep and Read.

## Resolved symbols

- `steps._write`: `.dev/eval-workspaces/exp-finding-followups/steps.py:57-70`
- `collect.collect_call`, reply write: `collect.py:104-112`
- `score._write`: `score.py:159-172`
- `issues.write_snapshot`: `issues.py:50-65`
- `drafts.write_drafts`: `drafts.py:150-172`

## Dependents

- `steps._write` is called inside `steps.py` by `answer_packets`, `collect`, `check_answers`, `reader_packets`, `check_packets` and `freeze`.
- `score._write` is called by `score.write_rows`, `score.write_result` and `steps.score`.
- `test_collect.py::test_collect_has_one_write` and `test_score.py::test_score_has_one_writer` count the write calls in the source text and forbid `open(`.

## Pre-check

- Files and symbols named by the plan exist at the lines above.
