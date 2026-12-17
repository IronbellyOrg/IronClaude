# Codegraph grounding

## Run state

- index_state: fresh (codegraph_status: 0 added, 0 modified, 0 removed)
- checked_at: 2026-12-03T12:13Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-802
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-802
- access mode: MCP tools
- token: graph:unsupported-language for `settle.sh` (shell is not an indexed language: Python, TypeScript, JavaScript, YAML only); Grep and Read are the floor for that file

## Resolved symbols

- `text_refused` in `src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh` (definition line 168, by Grep and Read)
- `_SECRET_PATTERNS`, `_PLACEHOLDER_PATTERNS`, `scan_content` in `src/superclaude/cli/audit/credential_scanner.py` (Read)
- `verdict_refuse` caller site at line 565 of `settle.sh`; `write_done` caller site at line 727

## Dependents

- `text_refused` callers (Grep, confirmed by Read): `verdict_load` (line 564, passes `$WORK/verdict.txt`) and `write_done` (line 727, passes the `--what` sentence file). Return contract: 0 means refused, 1 means accepted.
- `plugins/superclaude/skills/sc-closeout-protocol/scripts/settle.sh`: tracked byte-identical mirror, resynced by hand in commit 13a78f818.
- `credential_scanner.py` importers: `tests/audit/test_credential_scanner.py`, `tests/audit/test_ac_validation.py`. Not changed by this plan.
- `tests/skills/test_closeout_protocol.py`: `test_settle_script_source_scan` (no dash, no `python3`, no `src/superclaude` in the script), `test_verdict_refuses_an_agent_or_model_name_or_a_dash`, `_no_write_and_refused`.

## Pre-check

Floor (Grep, Glob, Read; shell is not indexed): 5 tasks checked. Every named file exists (`settle.sh` and its plugin mirror, `credential_scanner.py`, `tests/skills/test_closeout_protocol.py`, `refs/settle.md`, `refs/done-check.md`). `text_refused`, `verdict_refuse` (line 565), `_SECRET_PATTERNS` (10 entries) and the test anchors (`test_verdict_refuses_an_agent_or_model_name_or_a_dash` at line 2062) resolve. The two folders `src/superclaude/skills/sc-closeout-protocol` and `plugins/superclaude/skills/sc-closeout-protocol` are identical today (`diff -rq` empty). Unnamed dependents: none found; both `text_refused` callers are covered by Task 1 and Task 2.
