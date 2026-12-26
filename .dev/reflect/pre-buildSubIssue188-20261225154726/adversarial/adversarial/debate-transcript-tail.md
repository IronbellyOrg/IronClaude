
### Orchestrator fact check during Round 2

- Read `/home/coder/workspaces/worktrees/IronClaude/issue-1670/.dev/brainstorms/20261225-141602-exp-subtract-first/enrichment/case-census.py` lines 114-115: the "usable" filter of the script that built the starting list does require the start and accepted snapshots, the second review, the criteria block and the completion record. The V1 advocate's new evidence holds.
- The git behaviour behind X-003 (reading a tree into the index and writing it back does not look up file objects) was not run by anyone. The launch guard of this session refuses the commands needed for a throwaway test. The claim stays unverified by a run.

## Round 2.5: Invariant Probe

One independent fault-finder (claude-sonnet-5-6, not an advocate). Full result: `invariant-probe.md`. 12 items: 3 ADDRESSED (all LOW), 9 UNADDRESSED (0 HIGH, 6 MEDIUM, 3 LOW). No item overturns an agreed grade. Convergence is not blocked.

## Scoring Matrix

Winner = the card whose position both advocates backed after Round 2. Level: L1 surface, L2 structure, L3 state, guards and boundaries.

| Point | Level | Winner (consensus position) | Agreement | Confidence | Evidence summary |
|---|---|---|---|---|---|
| S-001 | L1 | V2: state the verdict plainly on the card | 2 of 2 | 85% | Both Round 1 statements |
| C-001 | L2 | V1: four first-pass points are rejected with reasons (pack format, replacements belong to part 6, and three more) | 2 of 2 | 85% | V2 advocate conceded in Round 1 |
| C-002 | L2 | V2: two cases sharing one archive file is not a defect | 2 of 2 | 90% | Plan line 89; both advocates |
| X-001 | L3 | V1: the unread starting list is Medium, not blocking. The repair compares the drawn ids with the list | 2 of 2 (V2 advocate changed position in Round 2) | 80% | Sub-issue lines 22-26 name the list but do not order a comparison; probe INV-011 adds that the list is the only id record independent of the new census code |
| X-002 | L3 | UNRESOLVED. V1 advocate: Medium, the starting list was built with the same conditions and today's count is unchanged. V2 advocate: Blocking (Decision), narrowed to the second-review and criteria-block conditions, because the specification's selection rule does not have them | 1 of 2 each | 50% | Specification lines 175-181; plan line 40; census script lines 114-115; probe INV-006 (26 cases with or without) |
| X-003 | L3 | V1: the archive completeness proof is Blocking (Safety). Mechanism not verified by a run | 2 of 2 | 75% | Plan lines 74-82 and 131; specification line 232; V2 advocate conceded its PASS on this was too broad |
| A-001 | L3 | QUALIFY: the list and the protecting refs described the same ids when made; that is not proof for the day of the real save | 2 of 2 | 80% | Probe INV-001 found 115 refs and all 26 eligible cases on the list today |
| A-002 | L3 | QUALIFY: a contradiction between two texts can be graded without a run; a claim about tool behaviour stays open until tested | 2 of 2 | 85% | Both Round 2 statements |

Points won: V1 3 (C-001, X-001, X-003). V2 2 (S-001, C-002). Unresolved 1 (X-002). Qualified, no winner: A-001, A-002.

## Convergence Assessment

- Points resolved: 7 of 8 (all by both advocates)
- Points unresolved: 1 (X-002: the grade of the extra eligibility conditions)
- Agreement score: 7 / 8 = 0.875, above the 0.75 threshold
- Taxonomy gate: passed (L1 1, L2 2, L3 5)
- Invariant gate: passed. Round 2.5 found no HIGH-severity UNADDRESSED item
- Final status: CONVERGED
- Round 3: skipped, depth=standard
- Handling of X-002: the grade stays Blocking (Decision) in the merged card. A disputed blocking grade is not lowered by the orchestrator, and correcting plan line 40 changes the required behaviour of the selection function. Both advocates accept the same repair: the selection function keeps only the specification's conditions, and the starting list is compared in the `prepare` command.
- Handling of the probe: the six MEDIUM items go into `refactor-plan.md`. Four sharpen an existing finding (INV-004, INV-009, INV-010, INV-011) and two are added as new Medium findings (INV-002, INV-012).
- Limit of this debate: the V2 advocate and the V2 card were both served by gpt-6.1-sol although haiku was requested. No claim of verified independence is made for that seat.
