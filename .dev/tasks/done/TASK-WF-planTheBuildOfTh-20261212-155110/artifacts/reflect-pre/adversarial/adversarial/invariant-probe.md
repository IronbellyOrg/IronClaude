# Invariant Probe Results

## Round 2.5 - Fault-Finder Analysis

| ID | Category | Assumption | Status | Severity | Evidence |
|---|---|---|---|---|---|
| INV-001 | state_variables | Task 5's "no tier-one match in SKILL.md" holds from Task 5 alone | ADDRESSED | LOW | SKILL.md:98 (`all five workstreams`) is a tier-one hit E8 omits; Task 3 (E6) removes it first (plan lines 45, 59, 72, 86). |
| INV-002 | state_variables | `make sync-dev` in Task 18 can finish | UNADDRESSED | LOW | Makefile:159-162 runs `pragmatic_helper.py --check`, exit 1 on drift outside the 16 files. I ran it: rc=0 today. Plan names no such precondition. |
| INV-003 | state_variables | Task 18 can delete stale guide copies from `.claude/` | ADDRESSED | LOW | `.claude/` holds only `cache` and `settings.json` (checked); round-1-advocate-1.md:13. Step is a no-op; `sync-dev` builds the mirror fresh. |
| INV-004 | guard_conditions | Task 1: snapshot test "fails if only one side changes" | UNADDRESSED | LOW | `_assert_present` (test_cli_install.py:458-461) fails only for a listed file that is missing; removing the lines alone passes. Harmless, Task 1 does both. |
| INV-005 | guard_conditions | Task 17: heading form "of its neighbours (`### Breaking:`)" | UNADDRESSED | LOW | CHANGELOG.md:7, the first subsection, is `### ccsession:`; `### Breaking:` sits at lines 79 and 88. "First" also shifts when sibling pieces land. |
| INV-006 | guard_conditions | Task 18's last `rg` has a decidable pass condition | ADDRESSED | MEDIUM | Consensus (b) flags the gap. I ran the command at HEAD: hits only in files the plan edits, plus 1 line of `release-procedure.md`. After the edits the residual should be that line and the new CHANGELOG heading. |
| INV-007 | count_divergence | 18 tasks; 16 files (14 edited, 2 deleted); design hit counts | ADDRESSED | LOW | `grep -c '^## Task '` = 18; plan line 20 lists 16 paths. `rg` at HEAD reproduces design section 3 tier-one counts (SKILL 17, CMD 4, PB 8, report 4, golden-rule 3). |
| INV-008 | count_divergence | Task 5 lists all tier-one patterns | ADDRESSED | LOW | Design section 3 has 10; plan line 93 names 9, omitting `(?:user\|sysop)-test-guide`. Its SKILL hits (189, 191) sit in paragraphs E8 deletes; Task 13 runs all 10. |
| INV-009 | count_divergence | Design line cites hold at HEAD 5d639ea68 | ADDRESSED | LOW | `git diff --stat 1b5ece8be HEAD` over the 16 files: HOW-WE-WORK L114 and commands.md L553 only; rows 237, 353 and commands.md 507, 520 keep their text; `cmp` of the two HOW-WE-WORK copies is clean. |
| INV-010 | collection_boundaries | The sweep after the deletions finds nothing stray | ADDRESSED | LOW | `rg`: fan-out-pattern.md has 0 hits; golden-rule's 3 hits (15, 18, 24) are all rewritten by E13; every other hit line falls in an E row; PB has 134 lines, D at L114, as E12 says. |
| INV-011 | interaction_effects | Tasks 14 and 15 (shared S13) cannot break each other | ADDRESSED | LOW | S13 test (test_how_we_work_routing_table.py:606-617) reads only the routing row; fixture tests (test_routing_refresh.py:172, 224-238) need a non-empty `stop` and the six `guide_phrases`, not the new text. |
| INV-012 | interaction_effects | New SKILL and CMD text cannot trip the verb audit | ADDRESSED | LOW | `WRITE_VERB_RE` (test_worker_contract.py:2833-2836) needs `git merge`, `gh pr` and the like; "merges it back" and E1 to E4 do not match. Only Task 2 runs the regex. |
| INV-013 | sufficiency_challenge | The 18 tasks alone leave the named tests green and `verify-sync` passing | UNADDRESSED | MEDIUM | Falsifier: a test already red at HEAD in the seven named targets; no task runs them before editing. I did not run pytest. Enumeration of readers (Grep over tests, src, Makefile, scripts, .github): test_post_release_base_branch.py, test_worker_contract.py (2825-2829), test_cli_install.py (217-224, 760-780, 808-814), tests/recommend, test_how_we_work_routing_table.py, test_routing_plugin_parity.py, test_release_procedure.py (41-42), eval suite PRC1-5 (not pytest), Makefile verify-sync. Each has a covering task; venv install is editable (test_cli_install.py:445-451). |

## Summary

- Total findings: 13
- ADDRESSED: 9 (INV-001, 003, 006 to 012)
- UNADDRESSED: 4 (INV-002, 004, 005, 013): HIGH 0, MEDIUM 1 (INV-013), LOW 3
- No blocking defect found.
