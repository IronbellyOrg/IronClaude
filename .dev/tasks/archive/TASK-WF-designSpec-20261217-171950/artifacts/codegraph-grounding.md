# Codegraph grounding for TASK-WF-designSpec-20261217-171950

## Run state

Regeneration run (route regenerate after the review of the first plan, package TASK-WF-designSpec-20261217-162800, now archived). No second readiness check: the one check of this run is reused.

- index_state: fresh
- checked_at: 2026-12-17T16:29:23Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-917
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-917
- access: mcp
- tokens: none

## Resolved symbols

Unchanged from the first plan (see the archived package's grounding note): the module tuple in `src/superclaude/cli/review/__init__.py` lines 19 to 38, `review_group` in `src/superclaude/cli/main.py` lines 606 to 608, `ClaudeProcess` in `src/superclaude/cli/pipeline/process.py` (`os.environ.copy()` at line 178, `reviewer_profile` lines 145 to 154), `validate_panel` exactly-one-fixed rule at `src/superclaude/cli/review/panel.py` line 246, `sha256_json` line 579, `gateway_alias` in `src/superclaude/skills/ccsession-tag/models.py` line 336, the proxy log lines 706 and 1071, `HomeIsolation.setup` needing `EvalConfig` at `src/superclaude/cli/eval/isolation.py` line 443. New in this revision: the line `env = os.environ.copy()` makes the call-environment override of Task 13 necessary (the reason `CLAUDE_CONFIG_DIR` is unset there).

## Dependents

The plan changes one existing file (`src/superclaude/cli/review/__init__.py`, one name added to the tuple) and adds 38 new files; dependents of the tuple are the review group loader and `tests/review/test_review_cli.py`. No existing symbol is renamed.

## Pre-check

Run after the plan was written (Grep, Glob and Read, no new readiness check). 52 repo paths named in the plan: 14 exist (listed in `artifacts/.precheck`), 38 are files the tasks create. Task numbers contiguous 1 to 24, 11 phases, all `Depends on:` lines name lower tasks, all seven criteria ids sit on `Covers:` lines (Task 2: REQ-917005, REQ-917006, REQ-917007; Task 12: REQ-917006; Task 24: REQ-917001 to REQ-917004). Gate self-check (`/tmp` script) printed GATE OK.
