# Codegraph grounding

## Run state

- index_state: fresh (MCP status: "Changes since index: 0 added, 0 modified, 0 removed")
- checked_at: 2026-12-26T11:48:53Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1678
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1678
- access: mcp
- tokens: graph:unresolved (the status answer also reports pending references from an interrupted index run, so caller lists may miss edges; every caller list below was cross-checked with Grep)

## Resolved symbols

- `MAX_ROUNDS` : src/superclaude/cli/issue_pipeline/approval_record.py:48
- `_ADOPTION_KEYS` : src/superclaude/cli/issue_pipeline/approval_record.py:148
- `_APPROVAL_KEYS` (approval rows, a different record kind; the name is taken) : src/superclaude/cli/issue_pipeline/approval_record.py:151
- `_row_is_valid` : src/superclaude/cli/issue_pipeline/approval_record.py:188
- `_read_row` : src/superclaude/cli/issue_pipeline/approval_record.py:236
- `adopt_create` : src/superclaude/cli/issue_pipeline/approval_record.py:283
- `adopt_mark` (rewrites the whole row it read, so extra keys survive a mark) : src/superclaude/cli/issue_pipeline/approval_record.py:354
- `_rounds`, `adopt_show` : src/superclaude/cli/issue_pipeline/approval_record.py:414, 470
- `_run_record` (round-limit refusal text) : src/superclaude/cli/issue_pipeline/cli.py:44
- `_ROUND` option help : src/superclaude/cli/issue_pipeline/cli.py:124
- `adopt_create_command` : src/superclaude/cli/issue_pipeline/cli.py:142
- H6 step : src/superclaude/core/WORKER-CONTRACT.md:471
- Handoff paragraph copies : src/superclaude/commands/issue.md:100, src/superclaude/skills/sc-issue-protocol/SKILL.md:172, src/superclaude/skills/sc-issue-protocol/refs/claim.md:160

## Dependents

- `adopt_create` callers (codegraph shown 52/52; Grep agrees): one production caller, `adopt_create_command` (src/superclaude/cli/issue_pipeline/cli.py:142); the rest are tests in tests/issue_pipeline/ (test_approval_record.py, test_approval_concurrency.py, test_approval_crash.py, test_discover.py, test_start_fault.py, test_stage_status.py, test_pending_list_cli.py, test_publish_ok.py, test_release.py) and tests/hooks/test_launch_level_guard_worker.py. Only two call sites open a round above the limit: tests/issue_pipeline/test_approval_record.py:1196 (helper) and :1220 (CLI). tests/issue_pipeline/test_approval_record.py:1122 passes `round=4` over a damaged history and expects `row-invalid`.
- `_row_is_valid` callers (3/3): `_read_row` and two tests in tests/issue_pipeline/test_approval_record.py (535, 567).
- `_read_row` for adoption rows: `_rounds` (approval_record.py:449) and the round-1 existence read in `record_create` (approval_record.py:505).
- Wording pins of H6: tests/skills/test_worker_contract.py (`_ROUND_RULE_PHRASES`, `_ROUND_RULE_GONE`, from line 8383) and tests/skills/test_issue_handoff_agreement.py (`_ROUND_PINS`, `_OLD_H6_WORDS`, from line 225).
- Wording pin of the handoff paragraph: tests/skills/test_issue_protocol.py (`HANDOFF_ROUND_SENTENCE` at line 1595, `HANDOFF_FILES` at line 1567).
- `round-approvals.md` is named only in src/superclaude/core/WORKER-CONTRACT.md:471 (Grep over src, tests, docs/user-guide, docs/architecture, plugins, scripts).
- docs/designs/decide-call-sites.md:1842 quotes the old handoff sentence as a dated design record; no task changes it.

## Pre-check

- Tasks checked: 4. Files named by tasks that exist: 9 of 9.
- Symbols and test names the tasks name resolve (Grep and Read; codegraph index fresh).
- Dependents of the touched symbols that no task names: none that need a change (the other `adopt_create` callers open rounds 1 to 3 only).
- Simple plan: no (`remediate.py complexity` printed `{"simple": false}`).
