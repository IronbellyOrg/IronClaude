# Code-graph grounding

## Run state

- index_state: fresh
- checked_at: 2026-12-24T02:54:18Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1731
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1731
- access: mcp
- note: the status answer reports references left unresolved by an interrupted index run, so caller edges may be missing (graph:truncated).

## Resolved symbols

- `.dev/issues/1104/research/run.py`: `load_module` :82, `jev_refusal` :470, `JEV_WAITS` :479, `call_jev` :482, `send_jev` :558, `_HEADING` :1272, `jev_request` :1400, `jev_screen` :1483, `threshold_for` :1433 (ranges :470-561 and :1350-1565 read).
- `src/superclaude/skills/sc-issue-protocol/scripts/fetch_candidates.py`: `clean` :129, `index_line` :142, `SUMMARY_CHARS` :43. Its sha256 equals the one in the study's `freeze.json`.
- `src/superclaude/skills/sc-issue-protocol/scripts/comment_scan.py`: `kinds_found` :36. Its sha256 equals the one in the study's `freeze.json`.
- Trial script of issue 1728 (another worktree, uncommitted, read lines 1-230): `QUESTIONS` :100, `build_requests` :178, `over_limit` :206, `BATCH` :48, `LIMIT` :46.
- Data folder of issue 1104: record, case and pool shapes read; 43 pairs, 31 distinct checks.

## Dependents

No existing symbol is changed by the plan; every task adds files. Imported, unchanged symbols: the ones listed above.

## Pre-check
