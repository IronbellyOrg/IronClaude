# Invariant Probe Results

## Round 2.5 - Fault-Finder Analysis

Agent: fault-finder-r25 (sonnet, independent, not an advocate). Probed the emerging consensus after Round 2 (MF-1 worker-contract audit, MF-2 Task 4/5 interim tests, MF-3 Task 11 "or" clause, MF-4 PATH list, MF-5 install test, MF-6 count wording) with the six categories. Evidence column is condensed from the agent's output; `V` marks entries the orchestrator re-read in the repository.

| ID | Category | Assumption | Status | Severity | Evidence |
|----|----------|------------|--------|----------|----------|
| INV-001 | guard_conditions | SKILL.md line 44 is the only write-verb-classified line that Tasks 7, 8 and 9 change | ADDRESSED | LOW | Table holds `test_worker_contract.py:4827-4831` (SKILL.md line 44), `:5087-5091` (SKILL.md line 74), `:4832-4846` (refs/promote.md lines 34-36); no plan task edits lines 74 or 34-36; run.md, helpers.md and the command file have no entries and no hits. |
| INV-002 | guard_conditions | The write-verb scan only matters for line 44 | UNADDRESSED | MEDIUM | V: the scan covers every file under `src/superclaude/{skills,commands,agents}` (`test_worker_contract.py:3233-3238`, `:3275-3296`), so the new `scripts/build-template.sh`, the new promote.md section and the command text are scanned; a header line that writes `gh api` or `gh pr` would be a new unclassified hit; no acceptance of Tasks 3-10 runs the audit. Folded into MR-1. |
| INV-003 | state_variables | Tasks 3 to 9 leave no test red that a later acceptance check runs | ADDRESSED | MEDIUM | `test_release_testing_e2e_install.py:827-832` asserts exactly four scripts; red from Task 3; first run in Task 10 (plan 170); already MR-5. |
| INV-004 | state_variables | Task 3's script shape is checked when Task 3 is accepted | UNADDRESSED | LOW | The script is not in `SCRIPTS` or `CODE_FILES` until Task 8 (`test_release_testing_protocol.py:56-60`); the shape checks (`:530-534`, `:228`, `:517-518`, `:772-777`) first run at Task 8. A deviation in Task 3 shows up at Task 8. |
| INV-005 | count_divergence | The line numbers the plan cites are the real ones when each task runs | UNADDRESSED | LOW | Tasks 2 and 3 add rows to SKILL.md, so by Tasks 7 and 8 the cited lines 44, 48, 64, 71, 78-80 and 100 have moved; a wrong line number on a true statement is a Note. |
| INV-006 | count_divergence | The counts the plan changes are right | ADDRESSED | LOW | Arms 3+3+4 = 10 becomes 11 (`test_release_testing_protocol.py:899`); installed scripts 4 become 5; NOT_OUTPUT spans 81-102; "the three scripts" is also stale at `common.sh:9` (V: a comment, found by grep; the agent also named the command file line 60, which the orchestrator's grep of `release-testing.md` did not find, so that part is dropped). |
| INV-007 | collection_boundaries | Task 4's hidden-`timeout` PATH folder lists the tools the script needs | UNADDRESSED | MEDIUM | V: plan 85 lists bash, jq, sed, awk, tr, date, sleep; it omits the fake `gh` (a file in `bin_dir`, first on PATH in `release_testing_fakes.py:430-437`), `dirname` and `cut` (`common.sh:190`). Folded into MR-4. |
| INV-008 | collection_boundaries | New prose can mention the helper's command freely | UNADDRESSED | LOW | After Task 8, any backticked span `scripts/build-template.sh run ...` in the seven text files is run as a command line (`test_release_testing_protocol.py:233-255`, `:852-871`); a span without all four flags fails. |
| INV-009 | interaction_effects | Task 9's ban on `gh workflow run` and `coder update` spans interacts with Task 3's header or SKILL.md text | ADDRESSED | LOW | `text_files()` is the seven Markdown files (`:143-145`); the `.sh` header and the command file are not scanned by that ban. |
| INV-010 | interaction_effects | The fix for MF-3 (lint and verify-sync must pass outright) is satisfiable | UNADDRESSED | MEDIUM | Unverified (lint was not run): a pre-existing base failure of `make lint` or `make verify-sync` would leave Task 11 unpassable; the spec compares only full-suite failures (source.md:198). Carried as a caveat of MR-3, not as a finding. |
| INV-011 | sufficiency_challenge | The consensus findings alone make the plan's tasks pass their acceptance checks | UNADDRESSED | MEDIUM | Falsifying conditions: INV-002; `docs/user-guide/commands.md:837` (STOP-rule prose) and `:847` ("What it writes") become stale while Task 11 edits only 827-835 and 853, and no test pins them; `docs/testing/release/G01-routing-help.md:188` names the old usage form; INV-010. Files checked and unaffected: test_release_testing_baselines, _coverage, _step_files, _templates, test_release_protocol.py:53, tests/core/test_how_we_work_*, tests/docs/test_release_procedure.py, the plugin mirror (no release-testing skill). The stale-docs items are outside the spec's section 5 list, so they are observations, not plan findings. |

## Summary

- **Total findings**: 11
- **ADDRESSED**: 4 (INV-001, INV-003, INV-006, INV-009)
- **UNADDRESSED**: 7
  - HIGH: 0
  - MEDIUM: 4 (INV-002, INV-007, INV-010, INV-011)
  - LOW: 3 (INV-004, INV-005, INV-008)
- By severity over all 11: HIGH 0, MEDIUM 5 (adds the ADDRESSED INV-003), LOW 6. (The agent's own closing line counted these differently; the counts above are recomputed from the table.)

## Invariant gate

Gate: count(HIGH and UNADDRESSED) = 0. Convergence is not blocked by invariants. The 4 MEDIUM UNADDRESSED items are warnings; INV-002, INV-007 and INV-010 were folded into the merged review as evidence or caveats (MR-1, MR-4, MR-3). `unaddressed_invariants` in the return contract is empty.
