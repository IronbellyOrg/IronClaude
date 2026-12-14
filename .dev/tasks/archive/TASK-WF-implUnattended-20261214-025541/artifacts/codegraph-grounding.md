# Codegraph grounding: TASK-WF-implUnattended-20261214-025541

## Run state

- index_state: fresh (`codegraph_status`: 0 added, 0 modified, 0 removed since the index)
- degraded note: the status answer also reports 212958 references left unresolved by an interrupted index run, so caller and impact rows may be incomplete. Token: `graph:unresolved` (recorded as a caveat, no stop). Every dependent below was found with Grep and Read, and no graph row is cited.
- checked_at: 2026-12-14T02:57:38Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-733
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-733
- access: mcp (the seven lookup tools are listed); `SUPERCLAUDE_CODEGRAPH_PRIMITIVES` is unset
- CLI version check (`codegraph --version` against the pin 1.6.2): not run, because MCP access is not affected by it

## Resolved symbols

Resolved with Glob, Grep and Read (the floor), because the source names files, headings and test helpers (mostly Markdown, which codegraph does not index) rather than code symbols.

- `src/superclaude/commands/implement.md`: 108 lines; `argument-hint` at line 7, Options table lines 54 to 61, `## Boundaries` at line 91; no `## Unattended mode` heading.
- `src/superclaude/skills/sc-implement-protocol/SKILL.md`: 221 lines; STOP table lines 31 to 54 (17 `E-*` rows plus `E-RESUME-NEEDED`), the "No other `E-*` codes" sentence at line 54, Wave 0 steps 1 to 9 at lines 58 to 85, Parallel at line 113, Q0 to Q8 loop at lines 121 to 157, Extras at lines 175 to 189, Follow-up print at lines 201 to 207.
- `src/superclaude/skills/sc-implement-protocol/refs/`: `commit-step.md`, `ledger.md` (268 lines; intro line 3 holds the staging sentence; resume rows R, P, H at lines 158 to 160), `managed-workspace.md` (96 lines; the "always staged" bullet at line 36), `qa.md` (380 lines; Halt table), `retry.md` (506 lines; `halt-examples` block, ruling eligibility).
- `src/superclaude/skills/sc-implement-protocol/scripts/archive_workspace.py`: ledger regexes at lines 42 to 68, `_parse_ledger` at line 181, `archive` at line 477, `main` at line 579. No `unattended_report.py` exists yet.
- `src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py`: loads `archive_workspace.py` by file path with importlib (lines 44 and 178), the precedent for reuse.
- `src/superclaude/skills/sc-spec-panel-stoprule-protocol/scripts/stoprule.py`: `sha256_text` line 49, `read_text` line 132, sentinel written at lines 1538 to 1541, `cmd_check` line 1600, `cmd_begin` line 401. `plugins/superclaude/skills/sc-spec-panel-stoprule-protocol/scripts/stoprule.py` also exists.
- `src/superclaude/core/WORKER-CONTRACT.md`: terms (section 1) lines 9 to 26; WC-9 line 42 to 47; WC-3 Ruling halt lines 59 to 65; D2 "After an `/sc:implement` stop" lines 341 to 365; section 5 brief template from line 484, slot rules lines 507 to 516, the 13-row flags table from line 520.
- `src/superclaude/core/HOW-WE-WORK.md` and `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md`: byte copy pair (checked by `tests/core/test_how_we_work_routing_table.py`, `tests/cli/test_how_we_work_install.py`).
- `tests/skills/test_worker_contract.py` (6250 lines): `NEVER_AS_WORKER` line 981, `P1_COMMANDS` line 997, `P2_COMMANDS` line 1015, `UNATTENDED_EXPECT` line 1032, `UNATTENDED_COMMANDS` line 1254, `_check_no_unattended_sections` line 1343, `test_p2_brief_table_rows_and_bullet` line 1511, `_check_p1_set` line 2302, `_check_p2_set` line 2500, `_P2_SET_DEFECTS` line 2517, `deferred:P4` entries at lines 3314 to 3418.

## Dependents

- Adding `implement` to `UNATTENDED_EXPECT` changes the result of every test that iterates it: the section test (line 1584), the removal tests (line 1596 and `_removals`), the nested-text test (line 2475) and the nested-list check (line 2493); `_check_p1_set` (lines 2300 to 2312), `_check_p2_set` (line 2500, `len(expect) == 23`) and the P1 and P2 negative tables (lines 2405 to 2425 and `_P2_SET_DEFECTS`) must learn a third set.
- `_check_no_unattended_sections` (line 1343) fails unless the set of command files with the heading equals the keys of `UNATTENDED_EXPECT`, so the command section and the test entry must land in the same task.
- The write-verb audit (the `WRITE_VERB_CLASSIFICATION` table, `deferred:P4` entries at lines 3314 to 3418) keys on exact audited line text: the `SKILL.md` Q2 untracked-files line, the `refs/ledger.md` intro line 3 and the `refs/managed-workspace.md` line 36. These three lines stay byte-identical; new lines under `skills/` must contain no git or gh write verb, and the new script lives under `skills/`.
- `tests/skills/test_implement_saved_prompt_rule.py` (lines 19, 86 to 87) and `tests/skills/test_implement_severity_static.py` (line 16) read files of the implement skill and its plugin copy, so the new script and edited refs are in their view.
- Plugin mirror: `plugins/superclaude/commands/implement.md` and `plugins/superclaude/skills/sc-implement-protocol/**` are identical to `src/` today (diff empty) and must stay so; `tests/commands/test_routing_plugin_parity.py` and `tests/recommend/test_routing_refresh.py` read the routing guide pair.
- Documents that state implement has no unattended mode: `docs/designs/issue-watcher-status-pipelines.md` lines 22 and 181, `docs/designs/issue-watcher-chain-map.md` lines 51, 141, 142, 371, 430, `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md` line 393, and `src/superclaude/core/WORKER-CONTRACT.md` line 351. Only that line of WORKER-CONTRACT.md is in scope (lines 43 and 45 of it already match the new mode).
- `implement_level_none` is produced in `src/superclaude/cli/issue_watch/cycle.py` and `audit.py` and covered by `tests/issue_watch/test_cycle.py` and `test_audit.py`; this plan does not touch them (issue Out of Scope, item B8).

## Pre-check

Run at the start of Wave 4 (read-only, no new readiness check; Grep, Glob and Read floor).

- Files the plan edits: all 21 named existing files resolve (command, skill, three refs, archive helper, stoprule verifier, remediate helper, contract, routing guide and its plugin copy, plugin implement command, orchestrator guide, the test files, `task.md` and `workflow.md` as style models).
- Files the plan creates: `unattended_report.py`, `test_implement_unattended.py`, `test_implement_unattended_report.py` are absent today, as planned.
- Anchors the tasks cite resolve: `SKILL.md` headings `## STOP table` (31), `## Wave 0` (58), `### Parallel` (113), `### Reviewer mode (no flag)` (117), `## Loop (Q0–Q8)` (121), `### Extras` (175), `### Whole-list review` (191), `## Done` (197); `qa.md` `## Halt table` (240) and `## Closed list of interrupts` (276); `implement.md` `## Codegraph` (87) and `## Boundaries` (91); HOW-WE-WORK `## Orca coordination` (368); `stoprule.py` `## Escalation to the user` (1413) and `sha256_text` (49); `remediate.py` `HELPER_PATH` (40).
- Correction made during the pre-check: `HELPER_PATH` is defined at lines 40 to 44 (the plan first said line 44); `P1_COMMANDS` is at line 997 (the note above first said 1002). Both are fixed in the plan and in this file.
- Dependents of the touched symbols that no task names: `tests/skills/test_implement_severity_static.py` (reads the implement skill files, line 16) is covered by the per-task "implement tests still pass" criteria, not by a task of its own. No other unnamed dependent was found.
- Not verified: the exact numbers of rows and commands that `WORKER-CONTRACT.md` section 5 states in prose (around lines 514 to 518) and that `test_p2_brief_table_rows_and_bullet` asserts; Task 11 tells the implementer to read and update them.
