# Codegraph grounding

## Run state

- index_state: fresh (codegraph_status: 0 added, 0 modified, 0 removed since the index)
- access: mcp
- checked_at: 2026-12-01T22:38:49Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-921
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-921
- tokens: none. The index holds python, yaml, javascript and typescript files; the two files this plan edits besides the test are Markdown, so Grep/Read are the evidence.

## Resolved symbols

- src/superclaude/skills/sc-issue-protocol/refs/chains.md: the `Bug, simple` row at line 14, the `Bug, medium` row at line 15, the note about `--depth quick` with `--fix` at line 21 (Read).
- docs/designs/sc-issue-command.md: the copy of the chain table, `Bug, simple` row at line 245, the same note at line 250, the "Superseded 2026-11-18" note at line 253 (Grep).
- tests/skills/test_issue_protocol.py: `chain_rows` helper used by `test_brainstorm_steps_have_no_handoff_and_use_default_models` (line 985) and `test_feature_simple_row_plans_directly_from_the_summary` (line 1002); `test_every_chain_flag_exists_in_its_command` (line 971) checks every flag in a chains.md code span against its command file.
- CHANGELOG.md: the bullet starting "Follow-up fixes after review of that change" under `[Unreleased]`, ending with "Refs #921" (Read earlier).

## Dependents

- `test_every_chain_flag_exists_in_its_command` reads chains.md code spans: the new row uses `--fix`, `--context`, `--scope` which exist in `src/superclaude/commands/troubleshoot.md`.
- `tests/skills/test_issue_worker_agents.py:464` holds the string `/sc:implement <REPORT.md path printed by step 1>` as a parser probe; it does not read chains.md (Grep).
- No other file under src/, plugins/ or tests/ contains the old simple-bug row text (Grep for "REPORT.md path").

## Pre-check

(filled in Wave 4)
