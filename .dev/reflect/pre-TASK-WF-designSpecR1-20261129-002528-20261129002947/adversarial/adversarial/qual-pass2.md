# Qualitative scoring, pass 2 (order: Variant 2 first, then Variant 1)

Keys: R2 = `.dev/reflect/pre-TASK-WF-designSpecR1-20261129-002528-20261129002947`; D = `R2/adversarial/adversarial/`; P = the plan `.dev/tasks/to-do/TASK-WF-designSpecR1-20261129-002528/TASK-WF-designSpecR1-20261129-002528.md`; S = its `source.md`; C2 and C1 = `R2/reviewer-cards/reviewer-2-card.md` and `reviewer-1-card.md`. Evidence quotes are at most 15 words. The criteria and layout follow `qual-pass2.md` of the first run; I1 to I5 are that file's E1 to E5 (collection boundaries, state interactions across tasks, guard-condition gaps, count divergence, interaction effects when fixes combine). Rule applied for R1 and R4 (as in the first run): a claim the debate retracted or found factually wrong fails R1; a claim the debate re-graded fails R4. Debate source: `D/consensus-after-round2.md`, the round 1 and round 2 advocate files, and `D/invariant-probe.md`. Plan lines the criteria rest on were re-read in P and S (P:26, 37, 40, 48, 52, 65, 75, 84, 95, 99, 109, 131, 155, 158, 159, 181, 192, 196, 198; S:248 to 281).

## Variant 2 (reviewer 2 card, opus class)

| Criterion | Evidence | Verdict |
|---|---|---|
| C1 Covers every item in the assigned slice | C2:30 "INF-006, 030, 039, 042, 043, 044, 045, 048, 050: P1 to P3 matches"; C2:31 seven rows delivered; C2:43 M-01 to M-09 walked | MET (1) |
| C2 Edge cases and failure scenarios | C2:16 "sessions become `ambiguous` and active hours drop while the P:112 tests pass" | MET (1) |
| C3 Dependencies and prerequisites | C2:12 "Task 8 `finalize` renamed `pending/`... No task says where the rebuild reads"; C2:20 Task 4 needs Task 6 manifest | MET (1) |
| C4 Each finding has a fix and a way to verify | Fix column on all 14 rows; C2:13 "Add the grep test to Task 3"; C2:18 "Plant a path that is dropped" | MET (1) |
| C5 States what is out of scope | C2:30 "deferred correctly at P:19"; P:19 "deferred on purpose, not dropped" | MET (1) |
| R1 No factual errors or retracted claims | C2:24 row 13 is C-013, not a defect (D/consensus:21); C2:36 G2 "confirmed" is X-002, not a defect; C2:20 row 9 is C-009, not a defect; C2:16 "Most folders" is false (18 of 53, round1-advocate-2:7) | NOT MET (0) |
| R2 Proposed fixes feasible within plan constraints | C2:12 "Rebuild from the first snapshot's raw, survey and interval file into a new pending folder" | MET (1) |
| R3 Terminology consistent | Grades "Blocking (Decision)", "Blocking (Missing)", "Medium", "Note" throughout; P:, S:, R: keys defined at C2:6 | MET (1) |
| R4 No internal contradictions or debate re-grades | C2:18 row 7 Medium, re-graded to Blocking (Decision) (X-001); C2:12 row 1 Blocking, re-graded to Medium (C-003); C2:19 row 8 Medium, re-graded to Note (C-008) | NOT MET (0) |
| R5 Claims supported by evidence in the card | C2:13 "S:268 'must cover every module that calls `gh`'" (S:268 matches); every row has a quote, with two small drifts (C2:50) | MET (1) |
| S1 Logical section order | C2:8, 27, 33, 41, 46: Findings, Coverage verdict, Confirmed T1 findings, Notes, Calibration | MET (1) |
| S2 Consistent hierarchy | One `##` per section; one findings table with the six fixed columns (C2:10) | MET (1) |
| S3 Separation of concerns | "Coverage verdict" (C2:27) kept apart from "Findings" and "Confirmed T1 findings" | MET (1) |
| S4 Navigation aids | Rows numbered 1 to 14; C2:6 "P = ..., S = ..., R = ..." key legend | MET (1) |
| S5 Review-card conventions | C2:12 "Affects the Task 11 rebuild (P:160) and the Task 5 guard"; limb in the grade column; no overall PASS or FAIL line (S-002, a Note) | MET (1) |
| L1 Unambiguous language | Row text is clear; shorthand "(repeats INV-008 and M-16)" (C2:13) is terse but not misleading | MET (1) |
| L2 Concrete rather than abstract | C2:16 P:109 "a path component of `cwd` is `issue-<N>`"; C2:12 P:48 "renames the `pending` folder" | MET (1) |
| L3 Each section has a clear purpose | C2:33 "Confirmed T1 findings" lists G1 to G5 with a grade for each | MET (1) |
| L4 Terms and short keys defined on first use | "INF-065" (C2:29), "G1" (C2:35), "O-9", "M-16", "INV-005" are never defined | NOT MET (0) |
| L5 Actionable next steps | C2:15 "Save the policy SHA-256 in ./artifacts; the builder refuses on a mismatch" | MET (1) |
| K1 At least 3 risks with impact | C2:15 "a policy edit before the builds of Tasks 6, 8 and 11 passes... Affects every build" | MET (1) |
| K2 Mitigation for each | Fix column filled on all 14 rows | MET (1) |
| K3 Failure modes and recovery | C2:17 "Scan all comments; fail only when fewer are found"; C2:12 rebuild without re-acquisition | MET (1) |
| K4 External dependencies and their failure | C2:44 "UNVERIFIED: whether `gh search issues` matches the HTML marker" and 30-day retention | MET (1) |
| K5 Validation mechanism to detect risks | Check named for Blocking rows 2, 4, 5 and 7 ("add a test", "builder refuses on a mismatch"); none for rows 1 and 3 | MET (1) |
| I1 Collection boundaries (empty, single, maximum) | none found (no empty, single or maximum population case; INV-006 multi-repository gap not raised) | NOT MET (0) |
| I2 State interactions across tasks | C2:12 "Task 8 `finalize` renamed `pending/` (raw, survey.json) to the first id" | MET (1) |
| I3 Guard-condition gaps | C2:17 "the guard either compares the search with itself or fails on search lag" | MET (1) |
| I4 Count divergence | C2:17 survey search count against acquired claimed-issue count (P:84); the nearest-rank formula mismatch (INV-005) is not raised | MET (1) |
| I5 Interaction effects when fixes combine | none found (the policy-hash fix in row 4 and the O-9 policy change in row 3 are never considered together; INV-010 and INV-011 not raised) | NOT MET (0) |

Subtotals (out of 5):

| Dimension | Score |
|---|---|
| Completeness (C1 to C5) | 5 |
| Correctness (R1 to R5) | 3 |
| Structure (S1 to S5) | 5 |
| Clarity (L1 to L5) | 4 |
| Risk coverage (K1 to K5) | 5 |
| Invariant and edge-case coverage (I1 to I5) | 3 |
| **Total** | **25 / 30** |

Edge-case floor check: 3 of 5, at or above 1. Variant 2 is eligible as base.

## Variant 1 (reviewer 1 card, haiku class)

| Criterion | Evidence | Verdict |
|---|---|---|
| C1 Covers every item in the assigned slice | C1:20-28 walks eight rows only; none found for the nine matched deferred rows (INF-006 to INF-050); Tasks 6, 8, 9, 12, 13 untouched | NOT MET (0) |
| C2 Edge cases and failure scenarios | C1:14 "A pre-existing tracked edit outside allowed prefixes is attributed to this work" | MET (1) |
| C3 Dependencies and prerequisites | none found (no finding names a missing Depends-on link or an ordering problem between tasks) | NOT MET (0) |
| C4 Each finding has a fix and a way to verify | Fix column on all 3 rows; C1:12 "Require that corrupted result to fail." | MET (1) |
| C5 States what is out of scope | C1:30 "The phase deferral is sound at P:19."; C1:38 G5 "not a defect" | MET (1) |
| R1 No factual errors or retracted claims | No finding retracted; C1:35 G2 and C1:36 G3 "not confirmed" match X-002 and X-003 (not defects) | MET (1) |
| R2 Proposed fixes feasible within plan constraints | C1:13 "Extend the check to visibility, survey and acquisition, allowing the two documented exceptions" (P:22 names two) | MET (1) |
| R3 Terminology consistent | Grades "Blocking (Decision)", "Blocking (Missing)", "Medium" with P and S keys defined at C1:6 | MET (1) |
| R4 No internal contradictions or debate re-grades | C1:37 G4 "confirmed as Note", re-graded to Medium (C-010, D/consensus:18); findings 1 to 3 hold | NOT MET (0) |
| R5 Claims supported by evidence in the card | C1:12 P:159 "a planted unmapped path makes it fail" against P:155 "lists unmatched paths as `unmapped:<top folder>`" (both match P) | MET (1) |
| S1 Logical section order | C1:8, 16, 32, 40, 44: Findings, Coverage verdict, Confirmed T1 findings, Notes, Calibration | MET (1) |
| S2 Consistent hierarchy | One `##` per section; one findings table with the six fixed columns (C1:10) | MET (1) |
| S3 Separation of concerns | C1:20 "Disagreements with the matrix" kept apart from the findings table | MET (1) |
| S4 Navigation aids | Rows numbered 1 to 3; C1:6 key legend "P = ... S = ..." | MET (1) |
| S5 Review-card conventions | C1:18 "FAIL: two blocking findings."; Blocking rows name the affected check and limb | MET (1) |
| L1 Unambiguous language | C1:12 "The required acceptance check cannot fail as described without rejecting permitted output." | MET (1) |
| L2 Concrete rather than abstract | C1:13 "P:52 limits its check to 'the module'; P:65 lists only survey-response cases" | MET (1) |
| L3 Each section has a clear purpose | C1:20 "Disagreements with the matrix" lists INF rows with plan lines | MET (1) |
| L4 Terms and short keys defined on first use | "INF-009" (C1:22), "G1" (C1:34) and "section 12.1 repairs" appear with no definition | NOT MET (0) |
| L5 Actionable next steps | C1:12 "Plant a path missing from all three accounting outputs" | MET (1) |
| K1 At least 3 risks with impact | Three findings, each with impact: check cannot fail (C1:12); unchecked modules (C1:13); false failure (C1:14) | MET (1) |
| K2 Mitigation for each | Fix column filled on all 3 rows | MET (1) |
| K3 Failure modes and recovery | none found (no runtime failure with a recovery path; all three rows are plan-text defects) | NOT MET (0) |
| K4 External dependencies and their failure | none found (C1:42 "This was a text review only"; no `gh`, search or retention failure raised) | NOT MET (0) |
| K5 Validation mechanism to detect risks | C1:12 "Require that corrupted result to fail."; C1:13 "Check repository naming, GET and absence of GraphQL mutations" | MET (1) |
| I1 Collection boundaries (empty, single, maximum) | none found | NOT MET (0) |
| I2 State interactions across tasks | C1:37 G4 "P:131 names the earlier snapshot and P:192 names the later one" | MET (1) |
| I3 Guard-condition gaps | C1:12 "The required acceptance check cannot fail as described" | MET (1) |
| I4 Count divergence | none found | NOT MET (0) |
| I5 Interaction effects when fixes combine | none found | NOT MET (0) |

Subtotals (out of 5):

| Dimension | Score |
|---|---|
| Completeness (C1 to C5) | 3 |
| Correctness (R1 to R5) | 4 |
| Structure (S1 to S5) | 5 |
| Clarity (L1 to L5) | 4 |
| Risk coverage (K1 to K5) | 3 |
| Invariant and edge-case coverage (I1 to I5) | 2 |
| **Total** | **21 / 30** |

Edge-case floor check: 2 of 5, at or above 1. Variant 1 is eligible as base.

## Totals

| Variant | C | R | S | L | K | I | Total |
|---|---|---|---|---|---|---|---|
| Variant 2 (opus, qa) | 5 | 3 | 5 | 4 | 5 | 3 | 25 / 30 |
| Variant 1 (haiku, analyzer) | 3 | 4 | 5 | 4 | 3 | 2 | 21 / 30 |
