# Codegraph grounding (TASK-WF-planSourceR3-20261201-082015)

## Run state

- index_state: fresh (codegraph_status at 2026-12-01T08:20Z: 4538 files, 0 added, 0 modified, 0 removed since the index)
- access: mcp
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-923
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-923
- tokens: none

## Resolved symbols

The source names documents, data files and two scratch scripts; the only code symbols are `band` and `FACTORS` in `scripts/complexity_facts.py` (read by the copied comparison scripts, not changed). Files were resolved with Glob, Read and Grep: `docs/reference/complexity-framework.md`, `docs/reference/complexity-evaluator-evaluation.md`, `docs/reference/README.md`, `.dev/issues/923/{blind-rescore,holdout-rescore,breadth-fix}.md`, `/tmp/impl923/{blind,holdout}/*` (scratch inputs, present).

## Dependents

No symbol is changed. `band` and `FACTORS` keep their callers (`tests/complexity_facts/test_complexity_facts.py`, the two copied comparison scripts). `test_labelled_set_table_matches_band` parses the Labelled set table of the framework document; no task edits a table row.

## Pre-check

Each file a task names exists (the four documents, the three records, the scratch inputs); the README has the two existing complexity rows the new row follows; no dependent of a changed symbol is unnamed because no code symbol changes.
