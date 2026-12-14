# Codegraph grounding: TASK-WF-issueSummary-20261212-012816

## Run state

- index_state: fresh (codegraph_status: 5562 files, 0 added, 0 modified, 0 removed since the index; latest file indexed 2026-12-12T01:27:43Z)
- checked_at: 2026-12-12T01:28Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1302
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1302
- access mode: MCP tools (codegraph_status, codegraph_search, codegraph_callers)
- note: the status line reports 192210 unresolved references from an interrupted index run, so caller edges may be incomplete; an empty caller answer is never read as "no callers". Every dependent below was confirmed by Grep and Read.

## Resolved symbols

- `RULE_PHRASES` (mapping rule name to a pair of section and phrase list): `tests/skills/test_worker_contract.py`, entries `peer-first-discovery` (line 727) and `peer-human-fallback-no-reply` (line 787); read by `_check_rule` and the parametrized tests `test_rule_check_fails_when_rule_removed` (line 1676) and `test_peer_rule_check_fails_when_must_becomes_may` (line 1693); `_contract()` is at line 1257.
- `_PEER_CLAUSES` (variable): `tests/core/test_how_we_work_routing_table.py:1004`, entries `peer-first` (line 1005) and `fallback-no-reply` (line 1018); used through `_check_peer_group`.
- `_check_peer_group`: `tests/core/test_how_we_work_routing_table.py:1031`.
- Mirror equality assertion: `tests/skills/test_worker_contract.py:4700` (`mirror.read_bytes() == guide.read_bytes()`).

## Dependents

- `_check_peer_group` callers (codegraph, confirmed by Read): `test_orca_coordination_states_the_peer_first_rule` (line 1037), `test_peer_check_fails_when_a_clause_is_removed` (line 1069), `test_peer_check_fails_when_must_becomes_may` (line 1078), all in `tests/core/test_how_we_work_routing_table.py`.
- Test `test_peer_rule_section_never_says_may` (`tests/skills/test_worker_contract.py:1712`) rejects the word "may" anywhere in the WC-18 section of the contract.
- Test `test_peer_rule_uses_installed_references_only` (`tests/core/test_how_we_work_routing_table.py:1055`) requires the guide's peer group to be ASCII and free of `src/superclaude`.
- Test `test_peer_rule_fixes_no_discovery_wait_or_wakeup` (`tests/core/test_how_we_work_routing_table.py:1061`) pins the unchanged disclaimer sentence.
- Rule text containing the two old phrases (Grep over src, plugins and tests): `src/superclaude/core/WORKER-CONTRACT.md:391,395`, `src/superclaude/core/HOW-WE-WORK.md:387,391`, `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md:387,391`; no other file states them.

## Pre-check

Read-only, after the gate passed (Grep and Read; codegraph rows used only as leads).

- Files named by tasks exist: the three rule copies, both test files, the evidence files named in Constraints (checks index, discovery, reply-wakeup), `./source.md`.
- Symbols resolve: `RULE_PHRASES` entries `peer-first-discovery` and `peer-human-fallback-no-reply`, `_PEER_CLAUSES` keys `peer-first` and `fallback-no-reply`, `_peer_group`, `_check_peer_group`, `_contract`, `test_peer_rule_section_never_says_may`, `test_peer_rule_fixes_no_discovery_wait_or_wakeup`.
- Line numbers cited in tasks match the files read in this run (contract 391, 395, 398; guide 387, 391, 392; pins 727, 787, 1005, 1018; mirror assertion 4700).
- Dependents of the touched text not named by any task: none found (Grep over src, plugins and tests for the two old phrases finds only the six rule lines and four pin lines the tasks cover).
- Result: 0 problems.
