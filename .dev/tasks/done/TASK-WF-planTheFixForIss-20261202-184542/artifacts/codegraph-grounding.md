# Codegraph grounding

## Run state

- index_state: stale (graph:stale)
- checked_at: 2026-12-02T18:46Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1094
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1094
- access: mcp (`codegraph_status` only; changes since index unknown and 183195 references pending from an interrupted index run)
- Consequence: lookups used Grep, Glob and Read (the floor). No graph row was cited.

## Resolved symbols

- `src/superclaude/core/WORKER-CONTRACT.md`: `### WC-16. Coordinator loop`, `### WC-18. Peer coordinator question (read-only)`, `**The sweep.**` paragraph (inside `### Liveness supervision`), `### Issue pipeline duties`. The checkout has no diff against `origin/integration` (both at 94e9ca1a98d20e246655e4d9730222e899ec665b), so the integration copy and the checkout copy are the same.
- `src/superclaude/core/HOW-WE-WORK.md`: `## Orca coordination` section, the peer bullet beginning `- **A coordinator asks the peer project's coordinator, read-only, before it asks a human.**`.
- `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md`: byte-identical to the source guide (`cmp` printed SAME); parity is enforced by `tests/commands/test_routing_plugin_parity.py`.
- `tests/skills/test_worker_contract.py`: `RULE_PHRASES` (peer entries around the `peer-*` keys), `_check_rule`, `test_rule_check_fails_when_rule_removed`, `test_peer_rule_section_never_says_may`.
- `tests/core/test_how_we_work_routing_table.py`: `_PEER_HEADING`, `_PEER_CLAUSES`, `_peer_group`, `test_peer_rule_is_outside_the_machine_read_tables`.

## Dependents

- A new bullet placed inside the peer group of the guide (between `_PEER_HEADING` and the next `\n- **`) would change what `_peer_group` reads; the plan therefore places the new guide bullet before the peer bullet.
- `test_peer_rule_section_never_says_may` scans from the WC-18 heading to `### Issue pipeline duties`; any new text placed there must avoid the word "may".
- The guide is read by `tests/commands/test_routing_plugin_parity.py`, `tests/cli/test_how_we_work_install.py`, `tests/recommend/` and `tests/core/test_claude_md_routing_block.py`; the level table in `src/superclaude/core/CLAUDE.md` is copied from the guide's level-table block, which this plan does not touch.
- `src/superclaude/cli/sweep/probes.py` and `tests/sweep/test_readonly.py` depend on host-wide worktree discovery; this plan does not change them.

## Pre-check

Floor (Grep, Read), index stale. 7 tasks checked: every named file exists (both test files, the parity test, the install test, the claude-md routing test, `tests/recommend`, `probes.py`); the helpers `_patched_copy`, `test_peer_rule_section_never_says_may`, `_peer_group` and `_check_peer_group` resolve. Dependents no task names: `tests/sweep/test_readonly.py` (unchanged on purpose, see Constraints).
