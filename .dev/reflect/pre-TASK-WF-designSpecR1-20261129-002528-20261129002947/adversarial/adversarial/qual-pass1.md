# Qualitative scoring, pass 1 (forward order: Variant 1, then Variant 2), second run

Judge basis: both cards read in full; plan lines P:19-26, 37-40, 48-52, 60-65, 71-76, 84, 95, 99, 109, 131, 155-159, 181, 192-198 and spec lines S:248-281 re-read; debate outcome from `consensus-after-round2.md`, both Round 1 and Round 2 advocate files, `diff-analysis.md` and `invariant-probe.md`. Each variant is scored alone. Evidence quotes are at most 15 words. A claim the debate retracted or re-graded counts against R1 (correctness).

Keys: P = `.dev/tasks/to-do/TASK-WF-designSpecR1-20261129-002528/TASK-WF-designSpecR1-20261129-002528.md`; S = its `source.md`; C1card / C2card = `reviewer-cards/reviewer-1-card.md` and `reviewer-2-card.md` in the run folder (line numbers are card lines). The invariant dimension uses I1 to I5, the same five criteria as E1 to E5 in the first run's file (collection boundaries, state interactions across tasks, acceptance checks that cannot fail, count divergence, interaction effects when fixes combine).

## Variant 1 (reviewer 1 card, haiku class)

| Criterion | Evidence | Verdict |
|---|---|---|
| C1 covers every item in the assigned slice (14 tasks, P0 build steps) | Findings touch Tasks 1, 3, 4, 11, 14 only; none on P:40, P:99, P:109 (consensus C-004 to C-006) | NOT MET (0) |
| C2 edge cases and failure scenarios | "A pre-existing tracked edit outside allowed prefixes is attributed to this work" (C1card:14) | MET (1) |
| C3 dependencies and prerequisites | Baseline "records no initial tracked-file contents" that P:192 needs (C1card:14); G4 snapshot order (C1card:36) | MET (1) |
| C4 success criteria: a fix and a way to verify each finding | Finding 3 fix "Record initial tracked differences and content hashes" names no check (C1card:14) | NOT MET (0) |
| C5 out of scope stated | "The phase deferral is sound at P:19." (C1card:30); G5 not a defect (C1card:38) | MET (1) |
| R1 no factual errors; retracted or re-graded claims count against | G4 "confirmed as Note" re-graded Medium (C-010); "other eight section 12.1 repairs are present" overstated (C-012, M-03 partial) | NOT MET (0) |
| R2 fixes feasible within plan constraints | "Plant a path missing from all three accounting outputs" (C1card:12); fits P:155-159 | MET (1) |
| R3 consistent terminology | "Blocking (Decision)", "Blocking (Missing)", "Medium", "Note" used identically in table and T1 lines (C1card:12-38) | MET (1) |
| R4 no internal contradictions | "FAIL: two blocking findings" (C1card:18) matches rows 1 and 2; INF-065 caveat reconciled (C1card:26) | MET (1) |
| R5 claims supported by evidence in the card | P:155 "lists unmatched paths as `unmapped:<top folder>`" and P:159 quoted; both match plan text | MET (1) |
| S1 logical section order | Findings, Coverage verdict, Confirmed T1 findings, Notes, Calibration (C1card:8-44) | MET (1) |
| S2 consistent hierarchy | Same H2 level for every section; one findings table | MET (1) |
| S3 separation of concerns | Findings table apart from "Coverage verdict", "Confirmed T1 findings", "Notes" | MET (1) |
| S4 navigation aids | Numbered rows 1 to 3; "Location (path:line)" column; P and S key line (C1card:6) | MET (1) |
| S5 review-card grade conventions | Rows open "Blocking (Decision):", "Blocking (Missing):", "Medium:" as the brief requires (C1card:12-14) | MET (1) |
| L1 unambiguous language | "The required acceptance check cannot fail as described without rejecting permitted output" (C1card:12) | MET (1) |
| L2 concrete rather than abstract | Fix names "visibility, survey and acquisition" and the two exceptions (C1card:13) | MET (1) |
| L3 each section has a clear purpose | "Disagreements with the matrix" lists INF rows one by one (C1card:20-28) | MET (1) |
| L4 terms and short keys defined on first use | Only P and S defined (C1card:6); "T1", "G1" to "G5", "INF-009" never defined | NOT MET (0) |
| L5 actionable next steps | "Extend the check to visibility, survey and acquisition" (C1card:13) | MET (1) |
| K1 at least 3 risks with impact | Three rows: check that cannot fail; untested `gh` modules; false failure of scope check | MET (1) |
| K2 mitigation for each | Every row has a Fix cell (C1card:12-14) | MET (1) |
| K3 failure modes and recovery | Finding 3 false-failure mode with fix "distinguish unchanged pre-existing differences" (C1card:14) | MET (1) |
| K4 external dependencies and their failure | Notes say only "text review only" (C1card:42); no search lag, cap or retention risk | NOT MET (0) |
| K5 a validation mechanism for detecting each risk | Finding 3 names no detecting check; findings 1 and 2 do (C1card:12-14) | NOT MET (0) |
| I1 collection boundaries (empty, single, maximum) | none found | NOT MET (0) |
| I2 state interactions across tasks | Task 1 baseline against Task 14 final check on pre-existing state (C1card:14) | MET (1) |
| I3 acceptance checks that cannot fail | "The required acceptance check cannot fail as described" (C1card:12; P:159) | MET (1) |
| I4 count divergence (counts, ranges, line numbers) | G4 asks only for snapshot identifiers (C1card:36); no count or range compared | NOT MET (0) |
| I5 interaction effects when fixes combine | none found; INF-065 needs finding 1 repair but no fix is tested against another | NOT MET (0) |

Subtotals (out of 5):

| Dimension | Score |
|---|---|
| Completeness (C) | 3 |
| Correctness (R) | 4 |
| Structure (S) | 5 |
| Clarity (L) | 4 |
| Risk coverage (K) | 3 |
| Invariant and edge-case coverage (I) | 2 |
| **Total (out of 30)** | **21** |

Edge-case floor check: Invariant and edge-case coverage is 2 of 5, at or above the floor of 1. Variant 1 is eligible as base.

## Variant 2 (reviewer 2 card, opus class)

| Criterion | Evidence | Verdict |
|---|---|---|
| C1 covers every item in the assigned slice (14 tasks, P0 build steps) | Rows touch Tasks 1, 3, 4, 5, 6, 7, 9, 11, 13, 14; "M-01 to M-09 each appear in the plan text" (C2card:43) | MET (1) |
| C2 edge cases and failure scenarios | "the guard either compares the search with itself or fails on search lag" (C2card:17); worded folders (C2card:16) | MET (1) |
| C3 dependencies and prerequisites | "The Task 4 acceptance needs the manifest that Task 6 writes" (C2card:20); Task 11 rebuild input (C2card:12) | MET (1) |
| C4 success criteria: a fix and a way to verify each finding | Rows 1, 3, 6, 8, 10, 11, 12 give a fix, no check ("Exempt O-9", C2card:14) | NOT MET (0) |
| C5 out of scope stated | "deferred correctly at P:19" (C2card:30); G5 "not a defect (S:281)" (C2card:39) | MET (1) |
| R1 no factual errors; retracted or re-graded claims count against | Row 1 re-graded Medium (C-003); row 7 to Blocking (X-001); "Most folders" false (18 of 53); G2 confirmed, rows 9 and 13 dropped | NOT MET (0) |
| R2 fixes feasible within plan constraints | "Rebuild from the first snapshot's raw, survey and interval file ... with no re-acquisition" (C2card:12) | MET (1) |
| R3 consistent terminology | "Blocking (Missing)", "Blocking (Decision)", "Medium", "Note" and P:/S:/R: keys throughout (C2card:12-25) | MET (1) |
| R4 no internal contradictions | Coverage verdict "INF-065 ... cannot run as written (#1)" matches row 1 (C2card:29); G3 Note points to row 1 | MET (1) |
| R5 claims supported by evidence in the card | R:625 "No value is proposed where the sources proposed none" quoted (C2card:14); two small drifts noted (C2card:51) | MET (1) |
| S1 logical section order | Findings, Coverage verdict, Confirmed T1 findings, Notes, Calibration (C2card:8-51) | MET (1) |
| S2 consistent hierarchy | Same H2 level for every section; one findings table | MET (1) |
| S3 separation of concerns | Findings table apart from "Coverage verdict", "Confirmed T1 findings", "Notes" | MET (1) |
| S4 navigation aids | Numbered rows 1 to 14; "Location (path:line)" column; P, S, R key line (C2card:6) | MET (1) |
| S5 review-card grade conventions | Grade column uses allowed labels; Blocking rows name "Affects the Task 1 check" (C2card:14) | MET (1) |
| L1 unambiguous language | "Affects the Task 11 rebuild (P:160) and the Task 5 guard" (C2card:12) | MET (1) |
| L2 concrete rather than abstract | "Save the policy SHA-256 in ./artifacts; the builder refuses on a mismatch" (C2card:15) | MET (1) |
| L3 each section has a clear purpose | "Coverage verdict" gives one line per INF group, delivered or deferred (C2card:29-31) | MET (1) |
| L4 terms and short keys defined on first use | P, S, R defined (C2card:6); "INV-005", "O-9", "T1", "INF-065", "M-03" are not | NOT MET (0) |
| L5 actionable next steps | "Accept `issue-<N>-*`; add a test" (C2card:16) | MET (1) |
| K1 at least 3 risks with impact | "Task 1 saves no policy hash, so a policy edit before the builds ... passes" (C2card:15) | MET (1) |
| K2 mitigation for each | Every one of 14 rows has a Fix cell (C2card:12-25) | MET (1) |
| K3 failure modes and recovery | Search lag false failure with fix "fail only when fewer are found" (C2card:17); rebuild without re-acquisition (C2card:12) | MET (1) |
| K4 external dependencies and their failure | "UNVERIFIED: whether `gh search issues` matches the HTML marker" (C2card:44); 30-day retention | MET (1) |
| K5 a validation mechanism for detecting each risk | Rows 1, 3, 6, 8, 10, 11, 12 name no detecting check (C2card:12-23) | NOT MET (0) |
| I1 collection boundaries (empty, single, maximum) | none found | NOT MET (0) |
| I2 state interactions across tasks | "Task 8 `finalize` renamed `pending/`" so the Task 11 rebuild has no input (C2card:12) | MET (1) |
| I3 acceptance checks that cannot fail | "The test cannot fail (every unmatched path is listed as `unmapped:`)" (C2card:18) | MET (1) |
| I4 count divergence (counts, ranges, line numbers) | Guard compares survey count with acquired count; search lag can make them differ (C2card:17; P:84) | MET (1) |
| I5 interaction effects when fixes combine | none found; row 3 fix not tested against P:26 constraint, row 4 fix not against row 3 | NOT MET (0) |

Subtotals (out of 5):

| Dimension | Score |
|---|---|
| Completeness (C) | 4 |
| Correctness (R) | 4 |
| Structure (S) | 5 |
| Clarity (L) | 4 |
| Risk coverage (K) | 4 |
| Invariant and edge-case coverage (I) | 3 |
| **Total (out of 30)** | **24** |

Edge-case floor check: Invariant and edge-case coverage is 3 of 5, at or above the floor of 1. Variant 2 is eligible as base.

## Totals

| Variant | C | R | S | L | K | I | Total (out of 30) |
|---|---|---|---|---|---|---|---|
| Variant 1 (haiku class, analyzer) | 3 | 4 | 5 | 4 | 3 | 2 | 21 |
| Variant 2 (opus class, qa) | 4 | 4 | 5 | 4 | 4 | 3 | 24 |
