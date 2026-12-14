# Invariant Probe Results

## Round 2.5 — Fault-Finder Analysis

Fault-finder: an independent agent on the `opus` alias (a class different from both debaters), read-only. Evidence cells are shortened by the orchestrator; every line number is the fault-finder's. Paths: WTEST is `tests/skills/test_worker_contract.py`, QTEST is `tests/commands/test_closeout_command.py`, COMMAND is `src/superclaude/commands/closeout.md`, SOURCE is the plan's `source.md`, PLAN is the regenerated plan.

| ID | Category | Assumption | Status | Severity | Evidence |
|----|----------|------------|--------|----------|----------|
| INV-001 | guard_conditions | Deleting the repaired O9 limit `` `/sc:closeout` itself `` from the whole contract leaves the key phrase and every other pin intact, so the message is "O9 limit" | ADDRESSED | HIGH | the check tests the key phrase before the limits (WTEST:4618-4620); the deletion test replaces the text in the whole file and expects "O9 limit" (WTEST:4642-4647); the new O9 text (SOURCE:310) reads "`/sc:closeout` itself ends the finished worker's terminal"; deleting the shortened limit leaves "ends the finished worker's terminal by Orca's release operation" whole; no other "`/sc:closeout` itself" occurs in `src/`, `tests/` or `docs/` |
| INV-002 | interaction_effects | Deleting the other new limit `releases only a terminal that closeout kept, before a hand-back round` touches nothing else checked | ADDRESSED | LOW | the phrase occurs only in the new O9 bullet (SOURCE:310); Task 7 uses a different word order (SOURCE:320, 324); the deletion test runs only `_check_standing_orders` (WTEST:4647) |
| INV-003 | state_variables | Saying the repair goes into "the matching text in the plan's source.md" is enough to stop the design from overruling the shortened pin | UNADDRESSED | MEDIUM | PLAN:20 says SOURCE section 13 wins; Correction 4 (SOURCE:440) still prescribes `` `/sc:closeout` itself ends ``; section 8 (SOURCE:312) still says `/sc:closeout itself ends` and "key-phrase tuple"; the repair must edit SOURCE:440 and :312 or add a later correction; the STOP-rule change needs its own entry in section 13 (section 6 SOURCE:277 and section 9.2 SOURCE:373 never mention it) |
| INV-004 | guard_conditions | The in-place edit of the STOP rule keeps every pin on that line and the 100-line budget | ADDRESSED | LOW | the rule is one line (COMMAND:41); the test looks for five substrings plus "usage block" and "no write" (QTEST:91-104); the wording "a flag with no value, except `--handback-clear`, which takes none" keeps them; no other test reads the STOP rules; the file has 98 lines and the cap test holds at 100 (QTEST:107-108) |
| INV-005 | collection_boundaries | The plugin copy of the command picks up the STOP-rule edit before Task 11 runs the byte-copy test | UNADDRESSED | LOW | Task 5 edits the command and then runs `cp -p` (PLAN:98-100); Task 11 needs the byte-copy test (PLAN:181, 186; QTEST:166-168); the STOP-rule edit belongs in Task 5's first paragraph, before the copy |
| INV-006 | sufficiency_challenge | After the two repairs no tracked document still describes the old command | UNADDRESSED | MEDIUM | `docs/designs/sc-closeout.md:144` (old command line), `:153` (`--dispatch` "used only to find the worker's task"), `:155` ("The two optional flags"), `:157` (STOP rule "a flag with no value" with no exception); Task 13 edits only lines 70, 366, 492 and 577 and says no sentence outside the contradicting ones changes (PLAN:211, 216); no test reads this document |
| INV-007 | sufficiency_challenge | The skill's intake knows that the command validated `--handback-clear` | UNADDRESSED | LOW | SKILL.md:18 names only `<PR>`, `--issue <N>` and `--dispatch <id>` as validated; Wave 0 says "Read the arguments the command validated" (SKILL.md:60); Task 4 adds step (e) passing `--handback-clear` (SOURCE:260) and never edits line 18; no test pins line 18 |
| INV-008 | guard_conditions | The STOP rules refuse a value given to `--handback-clear` | UNADDRESSED | LOW | the rules cover a missing or bad `<PR>`, an unknown flag, a flag with no value and a repeated flag (COMMAND:41); none covers a stray extra word; a stray value can only keep a terminal, because the script checks again (PLAN:50) |
| INV-009 | count_divergence | The counts the plan relies on survive both repairs | ADDRESSED | LOW | 100 command lines hold (INV-004); the 16 tokens, the 13 settlement tokens and the nine order bullets are unaffected (WTEST:4612-4613, 6012-6016) |
| INV-010 | interaction_effects | Task 11's ordered checks of the option list and the argument hint match whatever Task 5 writes | UNADDRESSED | LOW | the option test compares an ordered list (QTEST:60-61, :14) and the frontmatter test compares the whole hint (QTEST:57); Task 5 fixes neither position (PLAN:98); Task 5 should say the row goes after the `--dispatch` row and the hint ends with `[--handback-clear]` |
| INV-011 | sufficiency_challenge | Apart from INV-003 and INV-005 no other acceptance check is put at risk by the two repairs | ADDRESSED | LOW | every acceptance check that reads a touched file was checked (start-of-bullet, closing sentence, post-merge pins, weakening mutations at WTEST:5691-5700, the 13-token test, the never-as-worker check, the `--repo` scan); the only two ways "every check passes" could be false are an unreconciled SOURCE (INV-003) and a STOP edit placed after the copy (INV-005) |

## Summary

- **Total findings**: 11
- **ADDRESSED**: 5 (INV-001, 002, 004, 009, 011)
- **UNADDRESSED**: 6
  - HIGH: 0
  - MEDIUM: 2 (INV-003, INV-006)
  - LOW: 4 (INV-005, 007, 008, 010)

No HIGH-severity item is UNADDRESSED, so the invariant gate does not block convergence. The two MEDIUM items are carried into the merged card: INV-003 and INV-005 as repair scope of the two blocking findings, INV-006 as a Medium finding.
