# Qualitative scoring, pass 1 (forward order: Variant 1, then Variant 2)

Judge basis: each card read in full, plan lines P:19-25, 38, 56-61, 91-94, 104-125, 137-154, 163, 177, 184-190 and spec lines S:201-203 re-read; debate outcome from `consensus-after-round2.md`. Each variant is scored alone. Evidence quotes are at most 15 words. A claim the debate retracted or re-graded counts against R1 (correctness) and, where it applies, R4.

## Variant 1 (reviewer 1 card, haiku class)

| Criterion | Evidence | Verdict |
|---|---|---|
| C1 covers every item in the assigned slice (14 tasks, P0 build steps) | No finding on Tasks 12 or 13; misses P:38 and the floor of 10 at P:163 and P:177 (consensus C-005, C-006) | NOT MET (0) |
| C2 edge cases and failure scenarios | "test two repositories sharing an issue number"; "cap-reached search, an unreadable repository" | MET (1) |
| C3 dependencies and prerequisites | "Task 9 needs the dataset but depends only on the survey" | MET (1) |
| C4 success criteria: a fix and a way to verify each finding | Fix column exists, but findings 2, 6 and 9 name no check ("Add Task 6 as a dependency") | NOT MET (0) |
| C5 out of scope stated | "Deliberately deferred product phases are not missing deliverables"; "Later-phase deferral is sound" | MET (1) |
| R1 no factual errors; retracted or re-graded claims count against | Finding 5 "prohibits the test destination" withdrawn (X-002, pytest collects the path); finding 2 re-graded to Blocking (X-001); finding 9 overlooks P:19 | NOT MET (0) |
| R2 fixes feasible within plan constraints | "Check tracked changes and newly created untracked files; record pre-existing untracked inputs separately" | MET (1) |
| R3 consistent terminology | "Blocking (Missing)" and "Blocking (Decision)" used the same way in table and confirmations | MET (1) |
| R4 no internal contradictions | Verdict "Findings 1, 5, 7, 8 and 9 block" matches the five Blocking rows | MET (1) |
| R5 claims supported by evidence in the card | Every row carries quoted `P:`/`S:`/`R:` lines, e.g. "S:14 'Nothing under `src/` is built before Clay approves'" | MET (1) |
| S1 logical section order | Findings, Coverage verdict, Confirmed T1 findings, Notes, Calibration | MET (1) |
| S2 consistent hierarchy | Same H2 level for every section; one findings table | MET (1) |
| S3 separation of concerns | Findings table apart from "Coverage verdict", "Confirmed T1 findings", "Notes" | MET (1) |
| S4 navigation aids | Numbered rows 1 to 9; "Location (path:line)" column; P/S/R keys in the header | MET (1) |
| S5 review-card grade conventions | "Blocking (Decision)", "Medium"; Blocking rows begin "Affected action:" | MET (1) |
| L1 unambiguous language | "Affected action: accepting that the evidence phase changed no product code before approval" | MET (1) |
| L2 concrete rather than abstract | "P:189 `git diff --name-only` against `origin/integration`" named with the fix | MET (1) |
| L3 each section has a clear purpose | "Matrix disagreements, with plan lines" lists INF rows one by one | MET (1) |
| L4 terms and short keys defined on first use | P, S and R are defined, but "T1" and "F1" to "F8" are never defined | NOT MET (0) |
| L5 actionable next steps | Fix column: "Name the classifier consumer and say whether Task 11 rebuilds records" | MET (1) |
| K1 at least 3 risks with impact | "The check can pass while the constraint it verifies is false" | MET (1) |
| K2 mitigation for each | Every row has a Fix cell, e.g. "Compare two table builds from identical records" | MET (1) |
| K3 failure modes and recovery | "bounded retries and aborted publication are required; resume support is not" | MET (1) |
| K4 external dependencies and their failure | "API behaviour, search indexing, acquisition volume and transcript coverage remain unverified" | MET (1) |
| K5 a validation mechanism for detecting each risk | Findings 1, 2, 6 and 9 give no detection check; only some say "test both paths" | NOT MET (0) |
| E1 collection boundaries (empty, single, maximum) | "before treating zero hits as zero claims" (empty search); "cap-reached search" | MET (1) |
| E2 state interactions across tasks | "Add Task 6 as a dependency and name the snapshot used" | MET (1) |
| E3 acceptance checks that cannot fail | "The check can pass while the constraint it verifies is false" (P:189) | MET (1) |
| E4 count divergence (counts, ranges, line numbers) | none found | NOT MET (0) |
| E5 interaction effects when fixes combine | none found (no fix is tested against another fix or the existing state) | NOT MET (0) |

Subtotals (out of 5):

| Dimension | Score |
|---|---|
| Completeness | 3 |
| Correctness | 4 |
| Structure | 5 |
| Clarity | 4 |
| Risk coverage | 4 |
| Invariant and edge-case coverage | 3 |
| **Total (out of 30)** | **23** |

Edge-case floor check: Invariant and edge-case coverage is 3 of 5, at or above the floor of 1. Variant 1 is eligible as base.

## Variant 2 (reviewer 2 card, opus class)

| Criterion | Evidence | Verdict |
|---|---|---|
| C1 covers every item in the assigned slice (14 tasks, P0 build steps) | Rows touch Tasks 1, 3, 4, 6, 7, 8, 10 to 14; F7 covers Task 9; matrix walk incl. INF-032 | MET (1) |
| C2 edge cases and failure scenarios | "A raw page over 1000 KB blocks the commit"; "`-F per_page=100` ... sends POST and still passes" | MET (1) |
| C3 dependencies and prerequisites | "the classifier is created in Task 11, and Task 11 does not list `table.py`" | MET (1) |
| C4 success criteria: a fix and a way to verify each finding | Rows 7, 9, 11 and 14 give a fix but no check ("State that these tasks write into a provisional folder") | NOT MET (0) |
| C5 out of scope stated | "The deferral at plan:19 is sound. It names the deferred steps" | MET (1) |
| R1 no factual errors; retracted or re-graded claims count against | Row 11 "no task reads it" retracted (C-014, R:169 requires paging edits); rows 13 and 14 re-graded Blocking | NOT MET (0) |
| R2 fixes feasible within plan constraints | "Move this line to Task 6 acceptance as: `manifest.json` holds the SHA-256 of `policy.json`" | MET (1) |
| R3 consistent terminology | "Blocking (Missing)" and "Blocking (Decision)" with `plan:N`/`spec:N` keys throughout | MET (1) |
| R4 no internal contradictions | Row 5 "T1 F2, regraded" matches "confirmed with a changed grade, Medium to Blocking (Decision)" | MET (1) |
| R5 claims supported by evidence in the card | Row 3 quotes "plan:38" and "qa.md:27 'For each AC of Ti, cite `path:line`'"; Notes cite pytest `main.py:575-577` | MET (1) |
| S1 logical section order | Findings, Coverage verdict, Confirmed T1 findings, Notes, Calibration | MET (1) |
| S2 consistent hierarchy | Same H2 level for every section; one findings table | MET (1) |
| S3 separation of concerns | Findings table apart from "Coverage verdict", "Confirmed T1 findings", "Notes" | MET (1) |
| S4 navigation aids | Numbered rows 1 to 15; key line "`plan:N` = the plan file above, line N" | MET (1) |
| S5 review-card grade conventions | "Blocking (Missing)", "Blocking (Decision)", "Medium", "Note"; Blocking rows name "Affected action:" | MET (1) |
| L1 unambiguous language | "Affected action: Task 1 completion, which every other task depends on" | MET (1) |
| L2 concrete rather than abstract | "`git ls-files --others --exclude-standard` to the package `artifacts/` before any edit" | MET (1) |
| L3 each section has a clear purpose | "Coverage verdict" gives one line per INF row with delivered or not delivered | MET (1) |
| L4 terms and short keys defined on first use | Plan, spec and requirements keys defined, but "T1", "INF-009", "FR-66", "O-3" are not | NOT MET (0) |
| L5 actionable next steps | Row 4 fix: "show thin status at the illustration floors 5, 10 and 15" | MET (1) |
| K1 at least 3 risks with impact | "the distribution table Clay approves ... can differ from run to run" | MET (1) |
| K2 mitigation for each | Every row has a Fix cell, e.g. "Copy the gap rule and the thresholds into `manifest.json`" | MET (1) |
| K3 failure modes and recovery | "the abort itself is required ... only resume is missing" | MET (1) |
| K4 external dependencies and their failure | "`gh` defaults to POST once parameters are added"; pre-commit hooks rewrite stored raw JSON | MET (1) |
| K5 a validation mechanism for detecting each risk | Rows 3, 7, 9 and 14 name no detection check; others do ("have the test check for it") | NOT MET (0) |
| E1 collection boundaries (empty, single, maximum) | "A raw page over 1000 KB blocks the commit" (maximum size) | MET (1) |
| E2 state interactions across tasks | "snapshot identifier is a hash of the raw files that Task 4 is still writing" | MET (1) |
| E3 acceptance checks that cannot fail | "`git diff` cannot see untracked files ... the check lists nothing and passes" | MET (1) |
| E4 count divergence (counts, ranges, line numbers) | "plan:163 'n under 10'" against "plan:137 'floors 5, 10 and 15'" | MET (1) |
| E5 interaction effects when fixes combine | "T1's fix ... would itself fail on folders that were already untracked before Task 1" | MET (1) |

Subtotals (out of 5):

| Dimension | Score |
|---|---|
| Completeness | 4 |
| Correctness | 4 |
| Structure | 5 |
| Clarity | 4 |
| Risk coverage | 4 |
| Invariant and edge-case coverage | 5 |
| **Total (out of 30)** | **26** |

Edge-case floor check: Invariant and edge-case coverage is 5 of 5, at or above the floor of 1. Variant 2 is eligible as base.
