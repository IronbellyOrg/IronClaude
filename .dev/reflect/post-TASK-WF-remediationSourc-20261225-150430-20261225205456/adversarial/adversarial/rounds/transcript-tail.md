
## Round 2.5: Invariant Probe

Eleven findings, see `invariant-probe.md` (table) and `rounds/round2.5-fault-finder.md` (full text). No HIGH UNADDRESSED finding. Three MEDIUM UNADDRESSED: INV-003 (the hard limit also needs the hook to finish inside its time limit; about 7,279 `orca-ide` words fit under the size cutoff and only 3,000 were timed), INV-004 (the compare run allowed 10 s where the live hooks get 5 s and 3 s, and logged no durations), INV-009 (the missed speed test and the hard limit meet at the time limit; the miss is an unlikely effect of this change because its input holds no Orca word). Two LOW UNADDRESSED: INV-006 (1360 of the 2040 compare runs can test the limit), INV-007 (the second-name row list skips one line-continuation row and has no row-count check).

## Scoring Matrix

"Winner" names the variant whose position stood after Round 2. Confidence is the mean of the advocates' stated confidences where they gave one.

| Diff Point | Taxonomy | Winner | Confidence | Evidence Summary |
|------------|----------|--------|------------|-----------------|
| S-001 | L1 | 2+3 | 60% | A card should state an overall verdict (Variant 2) and list what it checked without defect (Variant 3) |
| S-002 | L2 | 2 (label corrected to "not-audited") | 70% | All three in Round 2: an unaudited task is "not-audited"; Variant 2 is closest because it says no verdict was reached; Variants 1 and 3 conceded their "success" for unaudited tasks |
| C-001 | L3 | 2 on the gap, 1+3 on status | 70% | T1 status success with one Medium gap; no acceptance criterion (plan lines 71-74) names launch levels |
| C-002 | L3 | 3, plus Variant 2's gap as Medium | 80% | No blocking finding; Variant 2's advocate withdrew the FAIL |
| C-003 | L2 | 1 | 70% | T5 deviation class necessary; Variant 3 conceded (pr-notes.md:52 records the departure) |
| C-004 | L2 | 3 | 87% | Only Variant 3 audited the documents; its errors are on disk |
| C-005 | L3 | 1+3 | 88% | Code only adds refusals; confirmed by the fault-finder's branch enumeration (INV-010), with the time-limit condition open (INV-003, INV-004) |
| C-006 | L2 | 1+3 | 81% | The counter file is process bookkeeping; necessary |
| X-001 | L3 | 2 on the facts and on class Drift (2 advocates of 3); grade Medium (all 3) | 70% on grade, 55-60% on class | Facts true (test line 5120 runs level "W" only; originals run at four). Class: Drift per Variant 2 and 3 advocates (plan line 44 "wherever" is the coverage rule; nothing forced the narrowing; a code comment is not authorization); none per Variant 1 advocate (plan line 46 "each for a bound worker" reaches these rows through line 50). NOT AGREED on class |
| X-002 | L2 | 1 | 70% | Same as C-003 |
| X-003 | L2 | 2 (label corrected to "not-audited") | 70% | Same as S-002 |
| X-004 | L3 | 1+2 | 82% | Plan line 73 requires the pair test; Variant 3 withdrew F9; Variant 1 conceded it is not the only safeguard (worker rows 750 and 775) |
| U-001 | L3 | 2, regraded Medium | 82% | Real gap; nothing named rests on it; the fault-finder confirms the missing runs cannot differ today (INV-011) |
| U-002 | L2 | 3, Medium | 82% | Tenth failure (the edited guard's speed test) absent from pr-notes; all three Medium in Round 2 |
| U-003 | L2 | 3, Medium | 87% | t5-compare.log:137-138 shows `bash -c` now refused by the launch guard |
| U-004 | L2 | 3, Medium | 89% | "Not fixed" text remains at technical reference lines 363 and 1512 |
| U-005 | L2 | 3, Medium, not a deviation | 83% | Version 7 in the "At tag v6.4.0" column; the plan ordered the edit |
| U-006 | L2 | 3, regraded Note | 65% | All three in Round 2: Note; the case only refuses more and pr-notes.md:12 records it |
| U-007 | L1 | 3 (F6, F7, F8 Notes; F9 withdrawn) | 73% | Old `to-do` path confirmed at pr-notes.md:12 and 34 |
| U-008 | L1 | 1 (Notes) | 73% | Correctly graded as Notes |
| U-009 | L3 | 1 | 67% | Sound but inferred; the fault-finder raises it to an open Medium precondition (INV-003) |
| A-001 | L2 | QUALIFY (3 of 3) | n/a | The reflect run reran the four test files, lint and sync; the compare and fail-first runs were not rerun |
| A-002 | L3 | QUALIFY (3 of 3) | n/a | The compare ran one launch level plus a session with no record; the rest is code reading, which the fault-finder's enumeration supports |
| A-003 | L2 | QUALIFY (2), ACCEPT (1), same fact | n/a | The patch holds 13 of the 14 modified files; the fourteenth is the counter file |

Debate points won (sole or shared winner): Variant 1: 8 (C-001 status, C-003, C-005, C-006, X-002, X-004, U-008, U-009); Variant 2: 7 (S-001, S-002, C-001 gap, X-001, X-003, X-004, U-001); Variant 3: 12 (S-001, C-001 status, C-002, C-004, C-005, C-006, U-002, U-003, U-004, U-005, U-006, U-007).

## Taxonomy coverage
- L1: S-001, U-007, U-008 debated.
- L2: 13 points debated.
- L3: C-001, C-002, C-005, X-001, X-004, U-001, U-009, A-002 debated; Round 2.5 probed the guard state directly.
- No level has zero coverage; no forced round.

## Convergence Assessment
- Points resolved: 23 of 24
- Alignment: 96%
- Threshold: 80%
- Invariant gate: 0 HIGH UNADDRESSED; 3 MEDIUM UNADDRESSED (warning only)
- Status: CONVERGED
- Unresolved points: X-001, on the deviation class only (Drift, 2 advocates at 55% and 60%, against none, 1 advocate). The grade (Medium) and the task status (success) are agreed.
