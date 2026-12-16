# Adversarial Debate Transcript

## Metadata
- Depth: standard
- Rounds completed: 2 (Round 1 parallel statements, Round 2 sequential rebuttals), plus the Round 2.5 invariant probe. Round 3 skipped: depth=standard.
- Convergence achieved: 100% (21 of 21 debate points agreed after Round 2; 85.7% after Round 1)
- Convergence threshold: 80%
- Focus areas: correctness, coverage, deviation-classification
- Advocate count: 2 (Advocate for Variant 1, Advocate for Variant 2; agent spec: current model, default persona, no custom instruction, since no --agents flag was given)
- Agent failures: none
- Full advocate statements are kept verbatim on disk and are the source of truth for every quote below; this transcript records each statement's structure, key claims and positions rather than a second copy:
  - `debate/round1-variant-1.md`, `debate/round1-variant-2.md` (Round 1)
  - `debate/round2-variant-1.md`, `debate/round2-variant-2.md` (Round 2)
  - `debate/round2-5-fault-finder.md` (Round 2.5)

## Round 1: Advocate Statements

### Variant 1 Advocate (reviewer 1 card, analyzer; current model)
**Position**: V1 is the stronger card: every blocking claim holds against the real files, it alone finds the Task 6 half of the grep contradiction, the lane-id hardcode, the Task 5 to Task 6 ordering gap and the Task 12 baseline gap, and it grades the two final-gate defects CRITICAL. It concedes V2's live-refresh defect.

**Steelman of Variant 2**: same seven blocking defects in fewer words; V2-F6 holds a defect V1 missed (Task 3 refreshes live assignees for the closed #825 and #1163, which still carry swill-ib, so swill-ib is written back; verified in `william-removal/evidence/issues/825.json` and `1163.json`); V2-F1 ties check 2 to `source.md:17`; V2 names the blocking clause and audits the coverage matrix.

**Key strengths claimed**: (1) check 2 sized at 28 CLOSED rows with lines 79-80 quoted; (2) F1 and F2 stop Task 11 and the three tasks after it; (3) Task 6 grep contradiction (split4.sh line 25, comments 27 and 31); (4) both author-field lines 10955 and 10989 and the five real swill-ib assignees; (5) non-blocking coverage V2 lacks (F7 to F10); (6) grades follow the rule (F11 MINOR, F8 to F10 MAJOR non-blocking).

**Weaknesses identified in Variant 2**: V2-F5 graded blocking though Task 9 names a fallback; V2-F7 stops at Task 8; V2-F6 bundles two causes and cites one author block; inconsistent categories (F1 missing-requirement, F4 unpassable-check); flat MAJOR grading; narrower coverage; self-report says "OpenAI ChatGPT" under a haiku header (unverified provenance).

**Concessions**: V2 wins C-003; V1-F7 is its weakest blocking grade (about 60%); V1-F9 is a risk, not a proven fault; V1's block failed the parser twice; V1 names no blocking clause; CRITICAL has no written definition and V1's own boundary is soft; V1-F11's `--body-file` part is the weakest of four.

**Shared assumptions**: A-001 ACCEPT (`check-workmap.py` line 11 makes live mode the default; Task 11 passes no flag). A-002 QUALIFY (literal for numbers and exact searches; not where the plan carries its own correction clause). A-003 ACCEPT.

### Variant 2 Advocate (reviewer 2 card, qa; current model)
**Position**: V2 holds one defect that matters a great deal and that V1 missed (the live refresh writes swill-ib back into #825 and #1163, verified against the evidence files and a read-only `gh issue view`), plus the coverage-matrix audit it was briefed for. V1 is broader and more precise; the merged card should keep both sets.

**Steelman of Variant 1**: 11 findings against 8 with the same seven blocking, all verified; exact evidence (check 2 line, the assert, author lines 10955 and 10989); the right size of the check-2 problem (28 CLOSED: 4 Clay, 22 Ryan, 2 William); real defects V2 missed (Task 6 grep, snapshot omissions, Task 5 ordering, lane id); sensible grade shape.

**Key strengths claimed**: (1) the live-refresh defect breaks Task 3's zero check and the rewritten check 11; (2) the matrix audit omissions are real (`source.md` line 1 note (a), lines 19, 21, 24, 26); (3) V2 names the blocking clause and the spec line `source.md:17`; (4) V2 isolates the Task 8 contradiction; (5) V2's checked facts are right and its calibration is honest.

**Weaknesses identified in Variant 1**: misses the live-refresh defect, so V1-F3's implied cure fails; CRITICAL labels follow no stated rule; V1-F6 mixes two repair sites; V1-F3's "five not seven" repeats the Tier 1 card; literal versus intent reading inconsistent; parser rejections; no matrix audit.

**Concessions**: V2 missed six defects V1 found; V2-F5 is over-graded (MAJOR non-blocking at most); V2-F1 undercounts and is mis-categorised; V2-F6's range is partial; V2-F7 is the weakest blocking finding; V2's self-report does not match its header; V1 is more precise on blocking (7 of 7 hold against 6 of 7).

**Shared assumptions**: A-001 ACCEPT. A-002 QUALIFY (literal for numbers and exact searches, not for banner wording). A-003 ACCEPT, with a proposed boundary: CRITICAL only when the plan cannot finish without an owner-level decision, not just a text or script edit.

### Round 1 per-point positions

| Point | V1 advocate | V2 advocate | Agreed |
|---|---|---|---|
| S-001 | Equal | Equal | yes |
| S-002 | Equal | Equal | yes |
| S-003 | V2 | V2 | yes |
| S-004 | V1 | Equal | no |
| C-001 | V1 | V1 | yes |
| C-002 | V1 | Equal | no |
| C-003 | V2 | V2 | yes |
| C-004 | Equal | Equal | yes |
| C-005 | Equal | Equal | yes |
| C-006 | V1 | V1 | yes |
| C-007 | V1 | V1 | yes |
| C-008 | V1 | V1 | yes |
| C-009 | V2 | V2 | yes |
| X-001 | V1 | V1 | yes |
| X-002 | V1 | V2 | no |
| X-003 | V1 | V1 | yes |
| X-004 | V1 | V1 | yes |
| X-005 | V1 | V1 | yes |
| A-001 | Equal | Equal | yes |
| A-002 | Equal | Equal | yes |
| A-003 | Equal | Equal | yes |

Round 1 agreement: 18 of 21 (85.7%). Split: S-004, C-002, X-002. No A-NNN omissions by either advocate. Taxonomy coverage after Round 1: L1 (S-001, S-003, S-004), L2 and L3 all addressed.

## Round 2: Rebuttals

### Variant 1 Rebuttal (sequential, first)
- Concedes the live-refresh defect with no counter, and corrects V2's citation: the "outside the four" failure of check 11 is `check-workmap.py:232`, not 120-122 (those are check 4). Orchestrator check: line 232 holds `bad.append(f"#{k} is assigned to someone outside the four: ...")`; confirmed.
- Adopts V2's CRITICAL boundary (owner-level decision): V1-F1 stays CRITICAL because the way out is a decision (exclude the closed stories as `plan/excluded.tsv` row 895 once did, keep them and relax check 2, or mark them done) against `source.md:17`; V1-F2 becomes MAJOR (one mechanical fix: 3 becomes 2, plus the "three-epic" wording at line 50). Orchestrator check: `plan/excluded.tsv` line 11 reads `895	closed as completed on 27 Nov 11:10 Central (PR 907); ...`; `check-handoff-regressions.py` line 50 prints "three-epic"; confirmed.
- Splits V1-F6 into a Task 6 row and a Task 8 row; moves "five not seven" to its own MINOR row; states a literal-reading rule (literal for values an executor tests mechanically, not for a state name such as the ALL CHECKS PASS banner); concedes the parser failure and S-004 (Equal).
- Moves S-004 to Equal, C-002 to Equal (V2-F4 also uses `unpassable-check`), X-002 to V2.

### Variant 2 Rebuttal (sequential, second; saw both Round 1 statements and the V1 rebuttal)
- Confirms V2-F5 is MAJOR non-blocking; concedes V2-F1's sizing (28, recounted Ryan 22, Clay 4, William 2) and category; concedes V2-F6's bundling and partial range; concedes V2-F7 misses Task 6; concedes narrower coverage, while holding that V2-F8 is real because the matrix claims "coverage_pct_union: 1.0 ... Unmapped: none".
- Agrees check 2 meets the shared CRITICAL boundary and the three-epic assert does not (`check-handoff-regressions.py` has no E4, swill or william text, so the fix is the number alone).
- Concedes the `check-workmap.py:120-122` citation; the right lines are 230-232.
- Holds V1-F7 blocking at about 55% (Task 13's diff needs snapshot copies the Task 1 list omits), and names it the first row to demote.

### Round 2 per-point positions
Both advocates' updated tables (in `debate/round2-variant-1.md` and `debate/round2-variant-2.md`) agree on all 21 points: S-001 Equal, S-002 Equal, S-003 V2, S-004 Equal, C-001 V1, C-002 Equal, C-003 V2, C-004 Equal, C-005 Equal, C-006 V1, C-007 V1, C-008 V1, C-009 V2, X-001 V1, X-002 V2, X-003 V1, X-004 V1, X-005 V1, A-001 Equal, A-002 Equal, A-003 Equal.

Round 2 agreement: 21 of 21 (100%). No A-NNN omissions. Taxonomy coverage: L1, L2, L3 all addressed (gate passes; no forced round). Both advocates' updated grade tables are identical row for row (16 rows).

## Round 2.5: Invariant Probe

A single independent fault-finder probed the Round 2 consensus over the six categories (full text: `debate/round2-5-fault-finder.md`; assembled table: `invariant-probe.md`). Result: 24 items, 5 ADDRESSED, 19 UNADDRESSED (HIGH 5, MEDIUM 9, LOW 5).

CONVERGENCE BLOCKED after Round 2.5: 5 HIGH-severity UNADDRESSED invariants (INV-001, INV-009, INV-015, INV-018, INV-019).

### Invariant gate response (both advocates, after Round 2.5)
Both advocates were asked to answer each HIGH item with ACCEPT, REJECT or QUALIFY and to say how the merged card should reflect it (`debate/invariant-response-variant-1.md`, `debate/invariant-response-variant-2.md`).

| INV | V1 advocate | V2 advocate | Agreed handling in the merged card |
|---|---|---|---|
| INV-001 | ACCEPT | ACCEPT | Amend the live-refresh finding: three closed stories carry swill-ib live (#672, #825, #1163), not two; #672 enters through Task 3's "every issue whose assignees include swill-ib" clause |
| INV-009 | ACCEPT | ACCEPT | Amend the check-2 finding: check 2 loops over all 208 stories and fails 34 today (28 closed Iteration 4, 4 closed Later: #672, #1118, #1143, #1210, and 2 not found: GFxAI #79, #80 as keys 95079, 95080) |
| INV-015 | ACCEPT | ACCEPT | Add a shared-precondition note: the owner's answer on closed stories fixes the repair of the check-2, live-refresh, Task 3 grep, 17-versus-18 and check 11 rows; no grade changes |
| INV-018 | ACCEPT | ACCEPT | Amend both Task 3 rows: Task 3's bullets 1 and 2 contradict for #672, #825, #1163 whichever way the grep is scoped, so the two rows must be repaired together with one rule |
| INV-019 | ACCEPT | ACCEPT | Amend the check-2 finding: a check-2 decision is necessary but not sufficient for ALL PASS (check 5 fails on #869 in `start-waits.tsv`, check 11 on the three closed stories, check 12 on the first run) |

Orchestrator checks behind these amendments: `gh issue view` (read-only) shows #672 CLOSED with assignee swill-ib, #1118, #1143, #1210 CLOSED, and GFxAI #79 and #80 "Could not resolve"; `plan/SPLIT-ALL.tsv` has 208 rows; `plan/work-map/start-waits.tsv` line 2 is #869; `check-workmap.py:130-132` fails a start-wait key outside Iteration 4.

Both advocates also proposed new rows for defects only the probe found (INV-005, INV-007, INV-012 from both; INV-002 and a MINOR bundle of INV-006, INV-008, INV-014 from V2 only). They agree INV-005 and INV-012 are MAJOR non-blocking; they split on INV-007 (V1 non-blocking; V2 blocking at about 50 percent). These are not findings of either input card; the refactor plan records how they are carried.

After the response all 5 HIGH items are ADDRESSED (both advocates accept, and each is carried into the merged card by an agreed amendment). MEDIUM items remain as warnings (non-blocking by rule).

## Scoring Matrix

| Diff Point | Winner | Confidence | Evidence Summary |
|------------|--------|------------|------------------|
| S-001 | Tie (Equal) | 90% | Both advocates: the two layouts carry the same verdict and one line per blocking defect. |
| S-002 | Tie (Equal) | 90% | Each card bundles once (V1-F6 two repair sites, V2-F6 two causes); both bundles are split in the merge. |
| S-003 | Variant 2 | 95% | V2's claims name the blocking clause (Decision, Missing); V1's advocate conceded the point in Round 1. |
| S-004 | Tie (Equal) | 90% | Both headers disagree with their self-reports; no finding depends on it (V1 moved to Equal in Round 2). |
| C-001 | Variant 1 | 95% | V1 quotes the failing lines and sizes the defect beyond the two William stories; V2's advocate conceded sizing and category. |
| C-002 | Tie (Equal) | 90% | Same facts, lines and category in both cards (V1 moved to Equal in Round 2). |
| C-003 | Variant 2 | 95% | V2-F6 alone finds that the live refresh writes swill-ib back into closed stories; V1's advocate conceded with no counter. |
| C-004 | Tie (Equal) | 95% | Same verified facts: 23 rows, #376 and #1261 extra, #313, #825, #1163 absent. |
| C-005 | Tie (Equal) | 90% | Same verified fact: 18 Clay keys, 13 stay. |
| C-006 | Variant 1 | 95% | V1 also covers the Task 6 grep (split4.sh lines 25, 27, 31); V2's advocate conceded. |
| C-007 | Variant 1 | 90% | V1-F7 is a verified blocking snapshot gap and V1-F10 a second; V2-F5 is covered by Task 9's fallback (V2 conceded the over-grade). |
| C-008 | Variant 1 | 95% | Only V1 reports the Task 5 ordering gap and the E2-L13 hardcode; V2's advocate conceded. |
| C-009 | Variant 2 | 90% | Only V2 audits the coverage matrix, as briefed; the omissions are real against `source.md`. |
| X-001 | Variant 1 | 90% | CRITICAL fits check 2 under the boundary both advocates adopted (an owner-level decision is needed). |
| X-002 | Variant 2 | 95% | The three-epic assert has one mechanical fix, so MAJOR; V1's advocate withdrew CRITICAL. |
| X-003 | Variant 1 | 95% | Both author lines are 10955 and 10989; V2's range holds only the second; V2's advocate conceded. |
| X-004 | Variant 1 | 95% | `unpassable-check` fits check 2 and matches V2's own label for F4; V2's advocate conceded. |
| X-005 | Variant 1 | 95% | V2-F5 is non-blocking because Task 9 names its fallback; V2's advocate conceded. |
| A-001 | Tie (Equal) | 95% | Both ACCEPT: `check-workmap.py:11` makes live mode the default and Task 11 passes no flag. |
| A-002 | Tie (Equal) | 90% | Both QUALIFY the same way: literal for numbers and exact searches, not for banner wording or where the plan carries its own fallback. |
| A-003 | Tie (Equal) | 90% | Both ACCEPT; both adopt the boundary "CRITICAL only when the plan cannot finish without an owner-level decision". |

Points won: Variant 1 8, Variant 2 4, ties 9.

## Convergence Assessment
- Points resolved: 21 of 21
- Alignment: 100%
- Threshold: 80%
- Taxonomy coverage: L1 (3 points), L2 (9), L3 (9), all addressed; no forced round
- Invariant gate: blocked after Round 2.5 by 5 HIGH UNADDRESSED items; all 5 ADDRESSED in the gate response; 9 MEDIUM items remain as warnings
- Status: CONVERGED
- Unresolved points: none (one split outside the diff points: the grade of the probe-only item INV-007, recorded in the refactor plan)
