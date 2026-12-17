# Invariant Probe Results

## Round 2.5 - Fault-Finder Analysis

Fault-finder: one independent agent on sonnet (not an advocate). It read the debate transcript, the diff analysis, the plan and the repository. It ran no tests (its one attempt to run `make verify-sync` was blocked by the session's launch-level guard, so the sync baseline is unverified).

| ID | Category | Assumption | Status | Severity | Evidence |
|----|----------|------------|--------|----------|----------|
| INV-001 | interaction_effects | Tasks 1 to 9 leave the full tests/skills/test_worker_contract.py green because only the never-as-worker tuple and sentence change | UNADDRESSED | HIGH | test_worker_contract.py:2698-2709 scans every file under src/superclaude/skills, commands and agents for `git add\|commit\|push\|merge\|stash\|update-ref\|worktree add\|remove` and `gh pr\|api`; 4192-4193 fails on an unclassified hit; 4196-4201 fails on a stale classified line; plan Task 2 takes commands from SPEC lines 140 to 158 and SPEC.md:157 holds `gh pr merge --match-head-commit`; plan line 46 bans that token in refs only; plan line 104 (Task 7) runs the whole file |
| INV-002 | state_variables | Task 9 "Depends on: Task 3" is enough ordering | UNADDRESSED | MEDIUM | Task 9's new test reads src/superclaude/commands/coordinator.md, which Task 4 creates; `make verify-sync` passes only if `make sync-dev` runs after every src edit; `.claude/skills/sc-closeout-protocol/SKILL.md` is absent in this worktree, so `.claude/` is unsynced today |
| INV-003 | guard_conditions | Task 5 can copy closeout's file-table test with "a few lines" | UNADDRESSED | MEDIUM | test_closeout_protocol.py:3416-3418 `_table_paths` slices to `## Repository and GitHub`, which the new SKILL.md lacks (it has `## Waves`); 3421-3429 pins 12 files and the globs `scripts/*.sh`, `scripts/*.txt` |
| INV-004 | guard_conditions | The acceptance criteria that no test enforces are caught by the tests Task 5 lists | UNADDRESSED | MEDIUM | Task 5's list (plan line 79) has no test for: no `gh pr merge`, interrupt, tag or publish in refs; wave 0 ref does not say to load Orca's skill; no absolute path, dash or "deployed" in templates; same gap as consensus (c) for the writing-wave to template direction |
| INV-005 | count_divergence | Adding coordinator.md and a ten-row table disturbs no pinned count | ADDRESSED | LOW | test_routing_refresh.py:660 pins (43, 4) on the frozen fixture only; 661-662 compares shipped minus additions; no test pins a skill count or "ten waves" |
| INV-006 | interaction_effects | Other tests that enumerate commands, skills or the guide pass unchanged | ADDRESSED | LOW | frontmatter delimiters test, model-alias policy test, install retired-files test, Makefile lint-architecture (Checks 1, 2, 6, 8, 9), `## Unattended mode` absence check, guide-row parser (first cell `/sc:coordinator`, no `/sc:coordinator-protocol` token, ASCII), mirror identity tests; no test requires plugin copies of the new skill or command |
| INV-007 | interaction_effects | The developer-guide list at line 982 not updated is a test risk | ADDRESSED | LOW | the only test touching line 982 is test_closeout_protocol.py:3819-3825, which passes with or without `/sc:coordinator`; it is a documentation gap (the probe's text labels it "consensus (h)"; the debate's point (h) is the D08 glossary line and the developer-guide point is R1-3) |
| INV-008 | collection_boundaries | Skeleton edge cases (template `none`, no scripts/ folder) are handled by the copied checks | UNADDRESSED | LOW | closeout's check assumes scripts/ (3426); six of ten wave rows say `none`, so the parser must accept it; the `E-` token regex at test_closeout_protocol.py:3451 has no word boundary, so "prefixed `E-COORD-`" in SKILL.md would give a token `E-COORD` outside the error table |
| INV-009 | sufficiency_challenge | Tasks 1 to 9 alone green the full relevant test set | UNADDRESSED | HIGH | falsified by INV-001; also conditional on INV-002 and INV-003; "every writing step names a template" (source.md:11) is met by no test (consensus (c), INV-004) |

## Summary

- **Total findings**: 9
- **ADDRESSED**: 3
- **UNADDRESSED**: 6
  - HIGH: 2 (INV-001, INV-009)
  - MEDIUM: 3 (INV-002, INV-003, INV-004)
  - LOW: 1 (INV-008)

## Orchestrator disposition (Step 3 gate)

Gate rule: convergence requires zero HIGH and UNADDRESSED items. The gate is BLOCKED_BY_INVARIANTS (INV-001, INV-009) at depth standard; Round 3 does not run at this depth. Disposition:

- INV-001 (also INV-009, its consequence) is taken into the merged verdict as finding M5, with a one-sentence fix. The probe rated it HIGH when the new text contains the verbs; the orchestrator grades the merged finding Medium because it is conditional on text not yet written, Task 7's own acceptance run (plan line 104) catches it with a message that lists each line, the fix is mechanical, and no named decision, number or Done-when item changes. Both advocates had already settled A-002 at Medium in Round 2.
- The two HIGH items stay listed in `unaddressed_invariants` of the return contract (accepted risk, carried forward as M5), so the caller sees that the gate was blocked.
- INV-002, INV-003, INV-004 and INV-008 become Notes (M12, M13, M14): each is an adaptation detail in a test that the implementer writes, and the implementer's first run shows it. INV-004's writing-step half is the same gap as M3.
- INV-007 corrects a mislabel in the debate: R1-3 has no test consequence, which is why it stays Medium (documentation drift) and not higher.
