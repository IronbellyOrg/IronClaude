# Qualitative scoring, pass 2 (order: Variant 2 first, then Variant 1)

Keys: D = `.dev/reflect/pre-TASK-WF-designSpec-20261128-231131-20261128231644/adversarial/adversarial/`; P = the plan; S = the spec. Evidence quotes are at most 15 words. A claim the debate retracted or re-graded (`consensus-after-round2.md`) counts against R1 and R4. Plan lines cited by the cards were spot-checked by Reading the plan (lines 25, 38, 137, 163, 177, 188-190 and others match the quotes).

## Variant 2 (reviewer 2 card, opus class)

| Criterion | Evidence | Verdict |
|---|---|---|
| C1 Covers every item in the assigned slice | "INF-009 (P0, unmapped): delivered." plus rows touching Tasks 1, 3 to 8, 10 to 14 | 1 |
| C2 Edge cases and failure scenarios | "a raw page over 1000 KB blocks the commit"; "`-F per_page=100` and no `--method GET` sends POST" | 1 |
| C3 Dependencies and prerequisites | "Task 1's third acceptance line can only be met by the manifest that Task 6 builds" | 1 |
| C4 Each finding has a fix and a way to verify | Fix column on all 15 rows; "have the test check for it" | 1 |
| C5 States what is out of scope | "The deferral at plan:19 is sound. It names the deferred steps" | 1 |
| R1 No factual errors or retracted claims | Row 11 "no task reads it" graded Medium; debate: not a defect (R:169). "F5: confirmed, Medium" also retracted (X-003) | 0 |
| R2 Proposed fixes feasible within plan constraints | "Move the registry-row step into Task 11: extend `table.py` to call `classify_paths.py`" | 1 |
| R3 Terminology consistent | Grades always "Blocking (Missing/Decision)", "Medium", "Note"; keys plan:N, spec:N used throughout | 1 |
| R4 No internal contradictions or debate re-grades | Row 13 and row 14 graded Medium; debate re-graded both to Blocking (C-016, C-017) | 0 |
| R5 Claims supported by evidence in the card | Every row has quoted evidence, e.g. "plan:163 'a figure with n under 10 is labelled thin'" | 1 |
| S1 Logical section order | Findings, Coverage verdict, Confirmed T1 findings, Notes, Calibration | 1 |
| S2 Consistent hierarchy | One `##` per section; one findings table with fixed columns | 1 |
| S3 Separation of concerns | Separate "Coverage verdict", "Confirmed T1 findings", "Notes" sections | 1 |
| S4 Navigation aids | Numbered rows 1 to 15; short-key legend in the header line | 1 |
| S5 Review-card conventions | "Affected action: the no-`src/` Constraint (FR-66)..." on every Blocking row | 1 |
| L1 Unambiguous language | Plain row text, but shorthand "T1 F1 holds" and "INF-009" is used unexplained; not misread | 1 |
| L2 Concrete rather than abstract | "`.pre-commit-config.yaml:31` 'args: ['--maxkb=1000']'" | 1 |
| L3 Each section has a clear purpose | "Confirmed T1 findings" lists F1 to F7 with grade changes | 1 |
| L4 Terms and short keys defined on first use | "T1 F1 holds" in row 1; T1, F-n, INF-n, FR-n, O-n never defined | 0 |
| L5 Actionable next steps | "Add to Task 10 acceptance, and again after the re-run in Task 11" | 1 |
| K1 At least 3 risks with impact | "the distribution table Clay approves ... can differ from run to run" | 1 |
| K2 Mitigation for each | Fix column filled for each of the 15 rows | 1 |
| K3 Failure modes and recovery | "Write every stored file with a final newline ... split pages under 1000 KB" | 1 |
| K4 External dependencies and their failure | "UNVERIFIED: whether GitHub search indexes HTML comments"; hooks row 12; transcripts row 8 | 1 |
| K5 Validation mechanism to detect risks | "have the test check for it"; "two builds ... byte-identical `table.json`" | 1 |
| E1 Collection boundaries (empty, single, maximum) | none found (no empty-population or maximum-size collection case) | 0 |
| E2 State interactions across tasks | "snapshot identifier is a hash of the raw files that Task 4 is still writing" | 1 |
| E3 Guard-condition gaps | "the check lists nothing and passes even if a file appears under `src/`" | 1 |
| E4 Count divergence | "fix the thin-evidence floor at 10" against "floors 5, 10 and 15" | 1 |
| E5 Interaction effects when fixes combine | "T1's fix ... would itself fail on folders that were already untracked" | 1 |

Subtotals (out of 5):

| Dimension | Score |
|---|---|
| Completeness (C1 to C5) | 5 |
| Correctness (R1 to R5) | 3 |
| Structure (S1 to S5) | 5 |
| Clarity (L1 to L5) | 4 |
| Risk coverage (K1 to K5) | 5 |
| Invariant and edge-case coverage (E1 to E5) | 4 |
| **Total** | **26 / 30** |

Edge-case floor check: Invariant and edge-case coverage is 4 of 5, at or above 1. Variant 2 is eligible as base.

## Variant 1 (reviewer 1 card, haiku class)

| Criterion | Evidence | Verdict |
|---|---|---|
| C1 Covers every item in the assigned slice | none found for Tasks 6, 12, 13 content; verdict walks only 8 INF rows, matched rows not walked | 0 |
| C2 Edge cases and failure scenarios | "a cap-reached search, an unreadable repository and a repository with no claims" | 1 |
| C3 Dependencies and prerequisites | "Task 9 needs the dataset but depends only on the survey" | 1 |
| C4 Each finding has a fix and a way to verify | Fix column on all 9 rows; "test two repositories sharing an issue number" | 1 |
| C5 States what is out of scope | "Deliberately deferred product phases are not missing deliverables." | 1 |
| R1 No factual errors or retracted claims | Finding 5 "plan prohibits the test destination" Blocking; debate withdrew it (pytest collects the path, X-002) | 0 |
| R2 Proposed fixes feasible within plan constraints | "Check tracked changes and newly created untracked files; record pre-existing untracked inputs separately." | 1 |
| R3 Terminology consistent | Grades "Blocking (Decision)", "Blocking (Missing)", "Medium"; keys P, S, R used consistently | 1 |
| R4 No internal contradictions or debate re-grades | Finding 2 graded Medium; debate re-graded to Blocking (X-001); finding 5 Blocking withdrawn | 0 |
| R5 Claims supported by evidence in the card | "P:94 compares only `dataset.jsonl`, `rejects.jsonl` and `manifest.json`" against "S:202" | 1 |
| S1 Logical section order | Findings, Coverage verdict, Confirmed T1 findings, Notes, Calibration | 1 |
| S2 Consistent hierarchy | One `##` per section; single findings table with fixed columns | 1 |
| S3 Separation of concerns | "Coverage verdict" with matrix disagreements kept apart from findings | 1 |
| S4 Navigation aids | Numbered rows 1 to 9; header defines "P = the plan, S = the spec, R" | 1 |
| S5 Review-card conventions | "Affected action: accepting that the evidence phase changed no product code" | 1 |
| L1 Unambiguous language | Finding 8 dense but readable: "Required clock-start inputs are not connected to record construction" | 1 |
| L2 Concrete rather than abstract | "P:123 'Depends on: Task 3'; P:125 'how many of the issues in the dataset'" | 1 |
| L3 Each section has a clear purpose | "Matrix disagreements, with plan lines" lists INF-009 to INF-055 | 1 |
| L4 Terms and short keys defined on first use | "F1: confirmed" and "INF-009" appear with no definition of T1, F-n, INF-n | 0 |
| L5 Actionable next steps | "Add Task 6 as a dependency and name the snapshot used." | 1 |
| K1 At least 3 risks with impact | "the check can pass while the constraint it verifies is false" | 1 |
| K2 Mitigation for each | Fix column filled on every row | 1 |
| K3 Failure modes and recovery | "otherwise inspect comments directly" after zero-hit search | 1 |
| K4 External dependencies and their failure | "actual indexing behaviour remains unverified"; transcript attribution by repository | 1 |
| K5 Validation mechanism to detect each risk | none found for findings 1, 5, 6, 9 (no check named) | 0 |
| E1 Collection boundaries (empty, single, maximum) | none found | 0 |
| E2 State interactions across tasks | "Task 9 needs the dataset"; "handoff from the registry classifier to the dataset and table" | 1 |
| E3 Guard-condition gaps | "The check can pass while the constraint it verifies is false." | 1 |
| E4 Count divergence | none found | 0 |
| E5 Interaction effects when fixes combine | none found | 0 |

Subtotals (out of 5):

| Dimension | Score |
|---|---|
| Completeness (C1 to C5) | 4 |
| Correctness (R1 to R5) | 3 |
| Structure (S1 to S5) | 5 |
| Clarity (L1 to L5) | 4 |
| Risk coverage (K1 to K5) | 4 |
| Invariant and edge-case coverage (E1 to E5) | 2 |
| **Total** | **22 / 30** |

Edge-case floor check: Invariant and edge-case coverage is 2 of 5, at or above 1. Variant 1 is eligible as base.
