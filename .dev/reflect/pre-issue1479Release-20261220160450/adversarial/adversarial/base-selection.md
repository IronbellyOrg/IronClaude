# Base Selection: reviewer-card comparison

## Quantitative Scoring (50% weight)

Computed by a deterministic script (`quant-metrics.json`). RC: share of the plan's 12 tasks each card names. IC: 1 minus counted internal contradictions over finding rows and summary bullets (Variant 1: header "4 blocking" against summary "Blocking: rows 1-5"). SR: finding rows and bullets carrying a file:line anchor over all of them. DC: every "row N" or finding reference resolves inside its card. SC: H2 sections over the largest count.

| Metric | Weight | reviewer-1-analyzer-sonnet | reviewer-2-qa-haiku |
|---|---|---|---|
| Requirement coverage (RC) | 0.30 | 1.0000 (Tasks 1-12) | 0.5000 (Tasks 3, 5, 8, 9, 10, 12) |
| Internal consistency (IC) | 0.25 | 0.9231 (1 of 13) | 1.0000 (0 of 11) |
| Specificity ratio (SR) | 0.15 | 0.6154 (8 of 13) | 0.3636 (4 of 11) |
| Dependency completeness (DC) | 0.15 | 1.0000 | 1.0000 |
| Section coverage (SC) | 0.15 | 1.0000 (4 of 4) | 0.7500 (3 of 4) |
| quant_score | | 0.9231 | 0.7170 |

<!-- BEGIN VALIDATED SCORING -->
## Validated qualitative scoring

### Completeness (5 criteria)

| Criterion | Meaning | reviewer-1-analyzer-sonnet verdict | reviewer-1-analyzer-sonnet claim | reviewer-1-analyzer-sonnet evidence | reviewer-2-qa-haiku verdict | reviewer-2-qa-haiku claim | reviewer-2-qa-haiku evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| COMP-1 | Covers all explicit requirements from source input | MET | COMP-1 is met in reviewer-1-analyzer-sonnet | Adherence summary: 'Spec units audited: 12 tasks plus the source's end-to-end proof requirement' | MET | COMP-1 is met in reviewer-2-qa-haiku | Adherence summary: 'Spec units audited: 18, using the supplied source-requirement matrix' |
| COMP-2 | Addresses edge cases and failure scenarios | MET | COMP-2 is met in reviewer-1-analyzer-sonnet | Row 6: 'no task proves the exited end of the wait, send, or open --shell against real Orca' | MET | COMP-2 is met in reviewer-2-qa-haiku | Row 4: 'A run that never reaches the behaviour being tested can meet the listed criteria' |
| COMP-3 | Includes dependencies and prerequisites | MET | COMP-3 is met in reviewer-1-analyzer-sonnet | Row 3: tests that list the scripts folder depend on the script set; row 7: Tasks 8 to 10 never run ready first | MET | COMP-3 is met in reviewer-2-qa-haiku | Row 1: Task 5's grep depends on refs/promote.md:71, which no task edits |
| COMP-4 | Defines success/completion criteria | MET | COMP-4 is met in reviewer-1-analyzer-sonnet | Adherence summary: 'Blocking: rows 1-5. Medium: rows 6, 7. Note: row 8.' | MET | COMP-4 is met in reviewer-2-qa-haiku | Header: 'Review outcome: FAIL, blocking findings remain.' |
| COMP-5 | Specifies what is explicitly out of scope | MET | COMP-5 is met in reviewer-1-analyzer-sonnet | Notes: 'tests/skills/test_release_testing_templates.py and tests/commands/test_release_testing_command.py were not fully read' | MET | COMP-5 is met in reviewer-2-qa-haiku | Notes: 'No commands or tests were run, and no files were written.' |
| Subtotal |  | 5/5 |  |  | 5/5 |  |  |

### Correctness (5 criteria)

| Criterion | Meaning | reviewer-1-analyzer-sonnet verdict | reviewer-1-analyzer-sonnet claim | reviewer-1-analyzer-sonnet evidence | reviewer-2-qa-haiku verdict | reviewer-2-qa-haiku claim | reviewer-2-qa-haiku evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| CORR-1 | No factual errors or hallucinated claims | NOT MET | CORR-1 is not met in reviewer-1-analyzer-sonnet | Row 3(c) claims the record tests scan every script; the advocate conceded only the promote test does (test_release_testing_promote.py:463-477) | MET | CORR-1 is met in reviewer-2-qa-haiku | Calibrator: 'All four rows' citations checked out on disk' |
| CORR-2 | Technical approaches are feasible with stated constraints | MET | CORR-2 is met in reviewer-1-analyzer-sonnet | Row 2: 'By the plan's own rule, that pin of removed text is deleted, not rewritten.' | NOT MET | CORR-2 is not met in reviewer-2-qa-haiku | No evidence found: searched sections Deviations, Adherence summary, Notes; the calibrator noted 'The card gives no explicit fixes' |
| CORR-3 | Terminology used consistently and accurately throughout | NOT MET | CORR-3 is not met in reviewer-1-analyzer-sonnet | Row 5 text 'Blocking (Decision)' with label MEDIUM; header '4 blocking' vs summary 'rows 1-5' | NOT MET | CORR-3 is not met in reviewer-2-qa-haiku | Every row is category Drift while texts type Decision or Missing; labels all MEDIUM on Blocking rows |
| CORR-4 | No internal contradictions (cross-validated with quantitative IC metric) | NOT MET | CORR-4 is not met in reviewer-1-analyzer-sonnet | Header 'Total deviations: 8 (4 blocking, ...)' contradicts summary 'Blocking: rows 1-5' | MET | CORR-4 is met in reviewer-2-qa-haiku | Counts agree: 4 deviations, 14 adherent + 3 deviating + 1 unverified = 18 units |
| CORR-5 | Claims supported by evidence or rationale within the document | MET | CORR-5 is met in reviewer-1-analyzer-sonnet | Every Deviations row carries file:line evidence (e.g. row 1: refs/promote.md:71) | MET | CORR-5 is met in reviewer-2-qa-haiku | Every Deviations row carries file:line evidence (e.g. row 4: XC-cross-cutting.md:289-291, :364-366) |
| Subtotal |  | 2/5 |  |  | 3/5 |  |  |

### Structure (5 criteria)

| Criterion | Meaning | reviewer-1-analyzer-sonnet verdict | reviewer-1-analyzer-sonnet claim | reviewer-1-analyzer-sonnet evidence | reviewer-2-qa-haiku verdict | reviewer-2-qa-haiku claim | reviewer-2-qa-haiku evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| STR-1 | Logical section ordering (prerequisites before dependents) | MET | STR-1 is met in reviewer-1-analyzer-sonnet | Order: Deviations, Adherence summary, Notes, Correctness gaps | MET | STR-1 is met in reviewer-2-qa-haiku | Order: Deviations, Adherence summary, Notes |
| STR-2 | Consistent hierarchy depth (no orphaned subsections) | MET | STR-2 is met in reviewer-1-analyzer-sonnet | Single heading level (##) under one title; no orphaned subsection | MET | STR-2 is met in reviewer-2-qa-haiku | Single heading level (##) under one title; no orphaned subsection |
| STR-3 | Clear separation of concerns between sections | MET | STR-3 is met in reviewer-1-analyzer-sonnet | Correctness gaps kept in a separate advisory table from the Deviations table | MET | STR-3 is met in reviewer-2-qa-haiku | Notes separate unverified items from the Deviations table |
| STR-4 | Navigation aids present (table of contents, cross-references, or index) | MET | STR-4 final verdict for reviewer-1-analyzer-sonnet | Re-read: explicit cross-references to 'finding C-04 of the T1 card' and 'rows 1-5' meet 'cross-references' | MET | STR-4 is met in reviewer-2-qa-haiku | Cross-references: Notes cite 'Findings 3 and 4 cover these missing checks' and 'Finding 1' |
| STR-5 | Follows conventions of the artifact type | MET | STR-5 is met in reviewer-1-analyzer-sonnet | Follows the reflect-reviewer Output Format: header fields, Deviations table, Adherence summary, Notes, Correctness gaps | MET | STR-5 is met in reviewer-2-qa-haiku | Follows the reflect-reviewer Output Format: header fields, Deviations table, Adherence summary, Notes |
| Subtotal |  | 5/5 |  |  | 5/5 |  |  |

### Clarity (5 criteria)

| Criterion | Meaning | reviewer-1-analyzer-sonnet verdict | reviewer-1-analyzer-sonnet claim | reviewer-1-analyzer-sonnet evidence | reviewer-2-qa-haiku verdict | reviewer-2-qa-haiku claim | reviewer-2-qa-haiku evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| CLR-1 | Unambiguous language (no "should consider", "might", "as appropriate") | NOT MET | CLR-1 is not met in reviewer-1-analyzer-sonnet | Notes hedge: 'Other prose pins on the changed SKILL.md text may exist there'; row 3(c) 'would fail them' is conditional | MET | CLR-1 is met in reviewer-2-qa-haiku | Rows state outcomes directly, e.g. row 1 'cannot pass its own acceptance checks as written' |
| CLR-2 | Concrete rather than abstract (specific actions, not general principles) | MET | CLR-2 is met in reviewer-1-analyzer-sonnet | Row 3 names exact tests and lines (test_release_testing_e2e_install.py:849-857) | MET | CLR-2 is met in reviewer-2-qa-haiku | Row 4 names exact step-file lines (XC-cross-cutting.md:289-291, :364-366) |
| CLR-3 | Each section has a clear purpose statement or can be summarized in one sentence | MET | CLR-3 is met in reviewer-1-analyzer-sonnet | Each section is summarizable in one sentence (findings, counts, unread files, advisory gaps) | MET | CLR-3 is met in reviewer-2-qa-haiku | Each section is summarizable in one sentence (findings, counts, limits) |
| CLR-4 | Acronyms and domain terms defined on first use | NOT MET | CLR-4 is not met in reviewer-1-analyzer-sonnet | Domain terms used without definition: 'GnnC', 'Tier C', 'LIVE ready' | MET | CLR-4 final verdict for reviewer-2-qa-haiku | Re-read: the card defines no acronym because it uses none; its terms are the step file's own names |
| CLR-5 | Actionable next steps or decision points clearly identified | MET | CLR-5 is met in reviewer-1-analyzer-sonnet | Row 2 names the action: delete the pin of removed text; row 3: 'Task 4 only runs its own test file' | NOT MET | CLR-5 is not met in reviewer-2-qa-haiku | No evidence found: searched sections Deviations, Adherence summary, Notes; rows name affected actions but no next step |
| Subtotal |  | 3/5 |  |  | 4/5 |  |  |

### Risk Coverage (5 criteria)

| Criterion | Meaning | reviewer-1-analyzer-sonnet verdict | reviewer-1-analyzer-sonnet claim | reviewer-1-analyzer-sonnet evidence | reviewer-2-qa-haiku verdict | reviewer-2-qa-haiku claim | reviewer-2-qa-haiku evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| RISK-1 | Identifies at least 3 risks with probability and impact assessment | NOT MET | RISK-1 is not met in reviewer-1-analyzer-sonnet | No evidence found: searched sections Deviations, Adherence summary, Notes; severities are given but no probability | NOT MET | RISK-1 is not met in reviewer-2-qa-haiku | No evidence found: searched sections Deviations, Adherence summary, Notes; no probability assessment |
| RISK-2 | Provides mitigation strategy for each identified risk | NOT MET | RISK-2 is not met in reviewer-1-analyzer-sonnet | No evidence found: searched sections Deviations, Adherence summary, Notes; no mitigation per risk | NOT MET | RISK-2 is not met in reviewer-2-qa-haiku | No evidence found: searched sections Deviations, Adherence summary, Notes; no mitigation per risk |
| RISK-3 | Addresses failure modes and recovery procedures | MET | RISK-3 is met in reviewer-1-analyzer-sonnet | Row 7: 'no rule for what to do when a live run in Tasks 8 to 10 exposes a defect in live-session.sh' | MET | RISK-3 is met in reviewer-2-qa-haiku | Row 4: an unexercised safety probe would be accepted, a failure mode of the proof |
| RISK-4 | Considers external dependencies and their failure scenarios | MET | RISK-4 is met in reviewer-1-analyzer-sonnet | Row 7: 'the workspace may sit on an older head with a dead port forward' | NOT MET | RISK-4 is not met in reviewer-2-qa-haiku | No evidence found: searched sections Deviations, Adherence summary, Notes; no external dependency failure discussed |
| RISK-5 | Includes monitoring or validation mechanism for risk detection | MET | RISK-5 is met in reviewer-1-analyzer-sonnet | Row 3: no task re-runs the existing tests, so the validation mechanism misses the break | MET | RISK-5 is met in reviewer-2-qa-haiku | Row 4: the PRECONDITION counts are the validation mechanism the acceptance omits |
| Subtotal |  | 3/5 |  |  | 2/5 |  |  |

### Invariant & Edge Case Coverage (5 criteria)

| Criterion | Meaning | reviewer-1-analyzer-sonnet verdict | reviewer-1-analyzer-sonnet claim | reviewer-1-analyzer-sonnet evidence | reviewer-2-qa-haiku verdict | reviewer-2-qa-haiku claim | reviewer-2-qa-haiku evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| INV-1 | Addresses boundary conditions for collections (empty, single-element, maximum size) | NOT MET | INV-1 is not met in reviewer-1-analyzer-sonnet | No evidence found: searched sections Deviations, Adherence summary, Notes; no empty or single-element case | NOT MET | INV-1 is not met in reviewer-2-qa-haiku | No evidence found: searched sections Deviations, Adherence summary, Notes; no empty or single-element case |
| INV-2 | Handles state variable interactions across component boundaries | MET | INV-2 is met in reviewer-1-analyzer-sonnet | Row 7: workspace state between tasks (older head, dead port forward) crosses task boundaries | NOT MET | INV-2 is not met in reviewer-2-qa-haiku | No evidence found: searched sections Deviations, Adherence summary, Notes; no state interaction across components |
| INV-3 | Identifies guard condition gaps (missing validation, unguarded type assumptions) | MET | INV-3 is met in reviewer-1-analyzer-sonnet | Row 8: the a5_problems regex guard at test_release_testing_step_files.py:53,61 | MET | INV-3 is met in reviewer-2-qa-haiku | Row 4: the PRECONDITION guards of XC-cross-cutting.md:364-366 are missing from the acceptance |
| INV-4 | Covers count divergence scenarios (off-by-one, inclusive/exclusive ranges) | MET | INV-4 is met in reviewer-1-analyzer-sonnet | Row 3: the exact list of 7 scripts at test_release_testing_e2e_install.py:849-857 diverges once an 8th script exists | NOT MET | INV-4 is not met in reviewer-2-qa-haiku | No evidence found: searched sections Deviations, Adherence summary, Notes; no count divergence |
| INV-5 | Considers interaction effects when features or components combine | MET | INV-5 is met in reviewer-1-analyzer-sonnet | Row 3: the new script interacts with existing tests; row 7: Tasks 8-10 edits vs Task 12 'unchanged' | MET | INV-5 is met in reviewer-2-qa-haiku | Row 1: Task 5's deletions interact with the untouched refs/promote.md and the test at :1032-1035 |
| Subtotal |  | 4/5 |  |  | 2/5 |  |  |

### Qualitative summary and combined scores

| Candidate | Total MET | Denominator | Qualitative | Quantitative | Combined |
| --- | --- | --- | --- | --- | --- |
| reviewer-1-analyzer-sonnet | 22 | 30 | 0.73333333333333328 | 0.9230769231 | 0.8282051282166667 |
| reviewer-2-qa-haiku | 21 | 30 | 0.69999999999999996 | 0.71704545450000001 | 0.70852272724999998 |

### Edge Case Floor Check

| Candidate | Invariant subtotal | Eligible |
| --- | --- | --- |
| reviewer-1-analyzer-sonnet | 4/5 | true |
| reviewer-2-qa-haiku | 2/5 | true |

Floor suspended: false
Floor warning: None

### Selected base

reviewer-1-analyzer-sonnet
<!-- END VALIDATED SCORING -->

## Position-Bias Mitigation

Pass 1 evaluated Variant 1 then Variant 2; Pass 2 evaluated Variant 2 then Variant 1. Disagreements found: 2. Verdicts changed by reconciliation: 0 (both re-evaluations kept the Pass 1 verdict).

| Criterion | Variant | Pass 1 | Pass 2 | Agreement | Final |
|---|---|---|---|---|---|
| STR-4 | reviewer-1-analyzer-sonnet | MET | NOT MET | No | MET (explicit cross-references to "finding C-04 of the T1 card" and "rows 1-5") |
| CLR-4 | reviewer-2-qa-haiku | MET | NOT MET | No | MET (no acronym used; step-file names only) |

## Combined Scoring

| Variant | quant × 0.50 | qual × 0.50 | variant_score | Debate points won (Step 2) |
|---|---|---|---|---|
| reviewer-1-analyzer-sonnet | 0.4615 | 0.3667 | 0.8282 | 4 (S-001, C-001, C-005, C-006); S-002 unresolved; A-001, A-002 equal |
| reviewer-2-qa-haiku | 0.3585 | 0.3500 | 0.7085 | 5 (C-002, C-003, C-004, X-001, X-002) |

Margin: 0.1197 (above 0.05), so no tiebreaker applies.

## Selected Base: reviewer-1-analyzer-sonnet (Variant 1, analyzer, sonnet)

**Selection rationale.** Variant 1 covers all 12 tasks and holds the findings that decide whether the plan can run at all: the existing tests the new script breaks (row 3), the person-activation text left in `refs/promote.md` with its three pins (rows 1 and 2), the scripted-tier method missing from every task (row 4) and the unproven live paths (row 6). Both advocates agreed Variant 1 wins on those points (debate-transcript.md, Round 2).

**Strengths to preserve.** Rows 1, 2, 3(a)(b), 4, 6 and the two holding parts of row 7; the advisory correctness-gap table kept apart from the findings.

**Strengths to incorporate from Variant 2.** Row 3 (the source asks for ONE end-to-end proof task recorded under `.dev/issues/1479/proof/`), row 4 (Task 10's acceptance omits the PRECONDITION counts, the judge ruling and `shim writes refused: 0`), and row 2 as a Note (Task 3 rewrites a prose check). Also the debate's rejected shared assumption A-001 (SKIP versus never SKIP for A5), which both cards missed.
