# Adversarial Debate Transcript

## Metadata

- Depth: standard (Round 1 parallel, Round 2 sequential, Round 2.5 invariant probe; no Round 3)
- Rounds completed: 2 plus the invariant probe
- Convergence achieved: 100% of diff points (16 of 16), with the invariant gate blocked (see Convergence Assessment)
- Convergence threshold: 80% (default)
- Focus areas: correctness, coverage, deviation-classification
- Advocate count: 2 (Advocate 1 for card 1 on model alias opus; Advocate 2 for card 2 on model alias haiku). Judge and orchestrator: this session (model alias sonnet), a different class from both advocates.
- Input handling: both Round 1 statements and the Advocate 2 shared-assumption answers were cut off by the harness; Round 2 was re-run with a character limit and arrived whole. The launch-level guard blocks asking an agent to continue, so no text was recovered by messaging.

## Round 1: Advocate Statements

The full texts are in `round1-advocate-1.md` and `round1-advocate-2.md` (provenance notes at the top of each). Summary of what each established, with the evidence each cited:

- Advocate 1 (card 1): R1-1 holds, and it traced the mechanism (check order at `estimate_lookup.py:971-976`, early return at `:1410-1412`, `thin` set only at `:1437`, record test at `tests/skills/test_issue_estimate_record.py:493-501`). It conceded that card 2's QA-02 is right and larger (two of the six T-21 cases also pass before the change, `estimate_lookup.py:317-319` and `:765-769`). It claimed R1-2 as a Medium card 2 missed and graded R1-3 to R1-5 as form-only.
- Advocate 2 (card 2): steelmanned card 1 (a planned temporary failure is not a defect; requiring a lookup test to pass inside it is). It defended QA-01 as limited to the contradictory test gate and QA-02 as a separate Blocking finding (plan lines 100 to 111, `estimate_lookup.py:1477-1484`), and said card 1's evidence-path finding is real.

## Round 2: Rebuttals

Full texts: `round2-advocate-1.md`, `round2-advocate-2.md`. Both answered the four shared assumptions and both accepted the same repairs: regenerate the table right after Task 6 (making Tasks 7 to 12 depend on it) and split Task 3's acceptance into a fail-before list and a pass-both list. Remaining dispute from Advocate 2: card 1 overstates how fully it verified that Task 11 is the only exposed task; the judge checked it (see Scoring Matrix, A-002).

## Round 2.5: Invariant Probe

See `invariant-probe.md`: 7 findings; one HIGH UNADDRESSED (INV-001, Task 1 has the same pre-change flaw as QA-02) and one MEDIUM UNADDRESSED (INV-002, repair (a) must rewrite four plan passages).

## Scoring Matrix

| Diff Point | Winner | Confidence | Evidence Summary |
|------------|--------|------------|------------------|
| S-001 | tie | 90% | both cards have the same sections; both were cut off at the end |
| S-002 | tie | 90% | id scheme and grade labels differ in form only |
| C-001 | Variant 1 | 85% | both Blocking (Decision); card 1 carries the mechanism, Advocate 2 conceded it |
| C-002 | Variant 2 | 95% | only card 2 raised it; Advocate 1 conceded and widened it |
| C-003 | Variant 1 | 85% | only card 1 raised it; Advocate 2 agreed it is Medium |
| C-004 | Variant 1 | 70% | Note raised only by card 1; not disputed |
| C-005 | Variant 1 | 70% | Note raised only by card 1; not disputed |
| C-006 | Variant 1 | 75% | Note raised only by card 1; the calibrator confirmed lines 146 and 148 |
| C-007 | Variant 2 | 70% | Note raised only by card 2; the calibrator confirmed it |
| C-008 | Variant 2 | 90% | two Blocking findings is the right count; both advocates agree (and the probe adds a third) |
| C-009 | tie | 90% | complementary lenses |
| X-001 | tie | 80% | no conflict in outcome; Advocate 2's truncated sentence leaves it unconfirmed |
| A-001 | both accept | 90% | both ACCEPT: Task 13 says every other edit task is done (plan line 238) |
| A-002 | both accept, qualified | 80% | Advocate 1 ACCEPT; Advocate 2 QUALIFY (did not audit every helper); the judge checked: the claim-wiring test passes `REPO="Owner/Repo"` so it stops at the repository check (`estimate_lookup.py:968-971`) before the hash check, and `grep` finds the shipped table in five test files, of which only the record test (Task 11) and apply tests 593 and 739 (Tasks 3 and 13) can reach the hash check inside the window |
| A-003 | both qualify | 85% | checked anchors hold; Task 9's line 148 is wrong (R1-5) |
| A-004 | both accept | 85% | no task from 7 to 12 edits the hashed file |

Points where the advocates agree on the superior position: 16 of 16 (A-002 counts with its qualification recorded).

## Convergence Assessment

- Points resolved: 16 of 16
- Alignment: 100%
- Threshold: 80%
- Taxonomy coverage: L1 6 points, L2 5, L3 5 (all three levels covered, no forced round needed)
- Invariant gate: BLOCKED_BY_INVARIANTS at Round 2.5: INV-001 (HIGH, UNADDRESSED) was not debated by the advocates (depth standard has no later round). The judge verified INV-001 by Reading, and the merge adopts it as a Blocking finding with a repair, so no HIGH invariant stays open in the merged result; the contract still lists it under `unaddressed_invariants` because the debate itself did not address it.
- Status: CONVERGED on diff points, BLOCKED_BY_INVARIANTS by the gate; reported as partial.
- Unresolved points: none among S, C, X, A.
