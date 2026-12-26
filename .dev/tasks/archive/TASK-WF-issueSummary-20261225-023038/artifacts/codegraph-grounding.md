# Codegraph grounding

## Run state

- index_state: fresh (0 added, 0 modified, 0 removed since index)
- checked_at: 2026-12-25T02:30:40Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-775
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-775
- access mode: MCP tool `codegraph_status`; the lookups below were made with Grep and Read on the named lines (each range was read before it was cited)
- tokens: none

## Resolved symbols

| Symbol or file | Location (read) |
|---|---|
| `unchanged_since` | `src/superclaude/cli/issue_watch/predicates.py:426-448`; own-login exemption at `:443` |
| candidate skip site | `src/superclaude/cli/issue_watch/cycle.py:1742-1752` (`raise _Skip(why)`) |
| retry re-check site | `src/superclaude/cli/issue_watch/cycle.py:1914-1923` |
| `_decision` (audit decision line builder) | `src/superclaude/cli/issue_watch/cycle.py:1127` |
| skip reason table entry | `src/superclaude/cli/issue_watch/audit.py:74` |
| `marker_comments`, `advance_marker_comments` | `src/superclaude/cli/issue_watch/github.py:1460`, `:1485` |
| `argv_comments`, `_marker` | `src/superclaude/cli/issue_watch/github.py:336`, `:1227` |
| `ADVANCE_MARKER_PREFIX` | `src/superclaude/cli/issue_watch/predicates.py:17` |
| existing comment write (pattern) | `src/superclaude/cli/issue_pipeline/complete.py:446-459` |
| cycle entry from the CLI | `src/superclaude/cli/issue_watch/cli.py:137` |
| writer allow-list test | `tests/issue_watch/test_security_invariants.py:1179-1196` |
| runbook wording | `docs/designs/issue-watcher-setup.md:360`, `:575`, `:894`, `:1006` |
| issue templates | `.github/ISSUE_TEMPLATE/feature_request.yml`, `.github/ISSUE_TEMPLATE/other.yml` |

## Dependents

| Symbol | Dependents (Grep `unchanged_since\|edited_after_approval` under `src/`, each site read) |
|---|---|
| `unchanged_since` | calls confirmed at `src/superclaude/cli/issue_watch/cycle.py:1745`, `:1915` and `src/superclaude/cli/issue_pipeline/claim_status.py:173`. No task changes its signature or return value. |
| `.github/ISSUE_TEMPLATE/*.yml` | no test reads these files: the `ISSUE_TEMPLATES` hits in `tests/skills/test_issue_protocol.py:110` are the issue skill's own Markdown templates |
| writer allow-list | `tests/issue_watch/test_security_invariants.py:1186` scans every module of `issue_watch` and `issue_pipeline` |

## Pre-check

- Files named by tasks: all exist except the two the plan creates (`src/superclaude/cli/issue_watch/notice.py`, `tests/issue_watch/test_notice.py`).
- Symbols: `unchanged_since`, `advance_marker_comments`, `argv_comments`, `ADVANCE_MARKER_PREFIX`, `REASON_TABLE`, `_WRITER_MODULES` resolve at the lines above.
- Dependents of touched symbols that no task names: none found. `REASON_TABLE` is also mirrored by `src/superclaude/skills/sc-iteration-plan-protocol/data/release-pieces.json:66`, which Task 4 names.
- Count: 5 tasks checked, 0 missing files, 0 unresolved symbols, 0 unnamed dependents.
