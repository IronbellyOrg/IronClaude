# Codegraph grounding: TASK-WF-implUnattendedR1-20261214-035117

This package regenerates the plan of TASK-WF-implUnattended-20261214-025541 after its first review (route regenerate). The code facts below are carried over from that package's grounding note (same worktree, same HEAD dd1ba3ebb, no tracked file changed since) and were re-read from the files where the plan cites a line.

## Run state

- index_state: graph:unresolved (codegraph_status of this session reported 0 changed files but 212958 unresolved references, so no graph row is used as a citation)
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-733
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-733
- access mode: Grep, Glob and Read (the permanent floor)
- checked_at: 2026-12-14 (once for this issue, in the first package; not repeated)

## Resolved symbols

- `src/superclaude/skills/sc-implement-protocol/scripts/archive_workspace.py`: ledger regexes lines 42 to 68, `_parse_ledger` line 181.
- `src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py`: `HELPER_PATH` lines 40 to 44, importlib load line 178 (the precedent for loading a sibling script by path).
- `src/superclaude/skills/sc-spec-panel-stoprule-protocol/scripts/stoprule.py`: `sha256_text` 49, `read_text` 132, `check_evidence` 260 to 285, sentinel 1537 to 1542, `cmd_check` 1600, `--root` default 1941 to 1945.
- `tests/skills/test_worker_contract.py`: `P2_COMMANDS` 1015, `P1_COMMANDS` 997, `_check_p1_set` 2302, `EXPECTED_NESTING` 2480, `_check_p2_set` 2500, `_P2_SET_DEFECTS` 2517, literal nesting dict 2551 to 2561.
- `src/superclaude/core/WORKER-CONTRACT.md`: brief guard 16 to 22, WC-9 line 43, resume rules 341 to 365 (line 351 "Ruling relayed"), Ruling recording line 64, section 5 from 484, flags table 520.
- `src/superclaude/skills/sc-implement-protocol/SKILL.md` (221 lines): load line 20, STOP table 31 to 54, "No other E-* codes" line 54, Wave 0 step 1 line 60.

## Dependents

- Plugin twins checked byte for byte by `tests/skills/test_implement_commit_option.py` (lines 136 to 138), `tests/skills/test_implement_saved_prompt_rule.py` and `tests/commands/test_workflow_command.py` (204 to 220).
- Static classification of halt/Ruling wording: `tests/skills/test_implement_severity_static.py` (`_SITE` line 296).
- Resume and relay pins: `tests/skills/test_confirmation_channels.py` (lines 84 to 97, 391 to 399).
- Routing guide pins: `tests/core/test_how_we_work_routing_table.py`, `tests/skills/test_implement_commit_rules.py` (hint ending 119 to 120, ref files 216 to 253, 273 to 281).

## Pre-check

Run again after the reflect review (see the package REPORT.md); the named existing files were all confirmed to exist in the first package's pre-check and the three planned new files (`unattended_report.py`, `refs/unattended.md`, the two new test files) are absent as planned.
