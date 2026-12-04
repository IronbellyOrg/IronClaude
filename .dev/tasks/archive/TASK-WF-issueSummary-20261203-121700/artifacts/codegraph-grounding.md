# Codegraph grounding

## Run state

- index_state: fresh (files indexed 4914, changes since index: none); pending-resolution warning from an interrupted index run (caller edges may be missing)
- checked_at: 2026-12-03T12:17:00Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-801
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-801
- access: MCP `codegraph_status`
- token: graph:markdown-not-indexed (the contract is Markdown, so Grep and Read did the lookups)

## Resolved symbols

- `src/superclaude/core/WORKER-CONTRACT.md`: section 4 heading at line 75; `### WC-19. Project scope of every listing` at line 346; `### WC-18. Peer coordinator question (read-only)` at line 361; `### Issue pipeline duties` at line 388 (Read this run).
- `tests/skills/test_worker_contract.py`: `RULE_PHRASES` dict (peer entries from line 698), `test_contract_states_rule` (line 1358), `test_rule_check_fails_when_rule_removed` (line 1612), `test_peer_rule_section_never_says_may` (line 1648), `test_scope_rule_sits_directly_before_wc18` (line 1684) (Read this run).

## Dependents

- The WC-18 section scan (`test_peer_rule_section_never_says_may`) covers every line between the WC-18 heading and `### Issue pipeline duties`; text added there must not contain the word "may".
- `test_scope_rule_sits_directly_before_wc18` fixes WC-19 directly before WC-18, so the new rule goes after the WC-18 section.
- `test_wc3_wc13_wc17_stay_without_peer_route`: the WC-3, WC-13 and WC-17 bullets must not mention WC-18 or a peer; the new rule must not touch them.
- Other tests that read the contract (listed by Grep): tests/skills/test_coordinator_startup_contract.py, test_launch_prompt_handoff.py, test_issue_handoff_agreement.py; they read other sections and are rerun, not edited.

## Pre-check

Checked with Grep and Read (floor): both named files exist; the WC-18, WC-19 and duties headings and the named tests resolve (see Resolved symbols); the listed dependent tests exist. Dependents no task names: none (the three other contract-reading tests are named in Task 5). Result: 0 unresolved names, 0 unnamed dependents.
