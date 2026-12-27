# Grounding

## Run state

- index_state: stale (codegraph_status reports changes since index unknown and indexing in progress)
- access: none for this run; Grep and Read only
- checked_at: 2026-12-27T10:29:10Z
- worktree_root and projectPath: the checkout root
- token: graph:stale

## Resolved symbols

All under `.dev/eval-workspaces/exp-find-then-disprove/`, read in the file.

- `ftd/formats.py`: `validate`, `read_records`, `write_records`, `_ROW`, `_SHORT_FINDING` (lines 210-222), `_CALL` (250-264), `_LABEL_FIELDS` (296-299), `_CHECK_FIELDS` (300-302), `_CASE` and `_DEFECT` (150-180)
- `ftd/grade.py`: `file_key` (line 24)
- `tests/conftest.py`: puts the folder on the import path
- `tests/test_arm_a_purity.py`: `NAMES`, `named`, `read`

## Dependents

This plan changes no existing function. New files only, plus README.md and LEFT-OUT-RULES.md. Callers of `grade.file_key`: `ftd/grade.py`, `ftd/hunks.py`; its behaviour stays.

## Pre-check

Files named by the tasks exist or are new; `grade.file_key` and the formats named above resolve. No unnamed dependent.
