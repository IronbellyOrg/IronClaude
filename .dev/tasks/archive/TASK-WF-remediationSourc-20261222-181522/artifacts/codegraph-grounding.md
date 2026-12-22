# Codegraph grounding

## Run state

- index_state: fresh (0 added, 0 modified, 0 removed since index; no init or index process running)
- checked_at: 2026-12-22T18:16:00Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1618
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1618
- access: mcp; codegraph 1.6.2 equals the pin
- tokens: none for the lookups below (the impact run of the troubleshoot step had graph:ambiguous for Budget, graph:truncated and graph:unresolved)

## Resolved symbols

- reflect config line 87 `_git(cwd, "show", f"origin/HEAD:{ROLES_FILE}")` in src/superclaude/cli/reflect/config.py (Read before citing)
- _coordinator_run: src/superclaude/cli/sweep/inbox_source.py:110, called by read (line 131)
- find_coordinator_run: src/superclaude/cli/coord_watch/target.py:66
- Budget: src/superclaude/cli/sweep/probes.py:190 with call_timeout (264), _remaining (289), spent (292), budget_reason (300)
- _accept: src/superclaude/cli/coord_watch/pending.py:249
- claim line 69 in src/superclaude/skills/sc-issue-protocol/refs/claim.md; test anchor test_claim_marks_the_criteria_block_as_untrusted_data at tests/skills/test_issue_protocol.py:2596

## Dependents

- find_coordinator_run: _coordinator_run (inbox_source.py:116), asks/module.py:196, coord_watch/module.py:106 and five tests in tests/coord_watch/test_target.py and tests/engine/test_callsite_inventory.py; its signature does not change
- _coordinator_run: read in inbox_source.py (line 131)
- _accept: deliver in pending.py (line 459) and the call at line 532; tests test_the_carry_over_takes_only_hold_and_join_records (tests/coord_watch/test_changes.py:1228) and a pending test (tests/coord_watch/test_pending.py:1143) must stay green
- Budget: 63 callers, mostly tests; production instantiations in src/superclaude/cli/asks/commands.py:70, src/superclaude/cli/coord_standing/owned.py:68, src/superclaude/cli/sweep/commands.py:575; a new method changes none of them

## Pre-check

Files named by the tasks exist (checked 2026-12-22). Symbols resolve as listed. The test lines named in the source (test_base_precedence.py 77, test_cli_smoke.py 263 and 288, test_default_branch_agreement.py 42, test_inbox_source.py 390 and 678) come from the diagnosis and are read again by the executor before it edits.
