# Base Selection Report

Candidates (original invocation order, saved in `candidate-inputs.json` before evaluation): variant-1 = reviewer-1 card (sonnet class), variant-2 = reviewer-2 card (haiku class). Scoring record: `scoring-record.json`. Validator output: `validated-scoring.json`.

## Quantitative Scoring (50% weight)

The source for requirement coverage has no formal requirement IDs (the inputs are review cards), so section-level topic matching is used (scoring-protocol A.1 edge case). Seven topics the invocation requires of a card: (1) a findings-v2 block, (2) plan and spec citations, (3) a walk of spec section 10, (4) correctness evidence from repository files, (5) coverage of spec requirements, (6) deviation classification labels, (7) grade labels Blocking/Medium/Note.

| Metric | Weight | variant-1 | variant-2 |
|--------|--------|-----------|-----------|
| requirement_coverage | 0.30 | 6/7 (no deviation classification labels, topic 6) | 6/7 (no section 10 walk, topic 3) |
| internal_consistency | 0.25 | 1.00 (0 contradictions in about 10 claims; the prose grade names map onto the JSON severity and blocking flags) | 1.00 (0 contradictions in about 8 claims; the label Medium with severity MAJOR and blocking false was judged a vocabulary difference in reconciliation) |
| specificity_ratio | 0.15 | 1.00 (156 concrete tokens, 0 vague words) | 1.00 (89 concrete tokens, 0 vague words) |
| dependency_completeness | 0.15 | 1.00 (F1..F5 prose ids all resolve to the JSON block) | 1.00 (deviations n=1..4 and refs resolve; `INF-` ids are external records and excluded) |
| section_coverage | 0.15 | 1.00 (1 H2 of max 1) | 1.00 (1 H2 of max 1) |

The weighted quantitative score is the same for both candidates (see the Quantitative column of the validated block). The quantitative layer therefore does not separate them.

<!-- BEGIN VALIDATED SCORING -->
## Validated qualitative scoring

### Completeness (5 criteria)

| Criterion | Meaning | variant-1 verdict | variant-1 claim | variant-1 evidence | variant-2 verdict | variant-2 claim | variant-2 evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| COMP-1 | Covers all explicit requirements from source input | MET | [COMP-1] Covers all explicit requirements from source input in variant-1 | summary: 'walked section 10 of the spec item by item against the tasks (every item is carried out...)' and 'checked every spec section 7 test case' | NOT MET | [COMP-1] Covers all explicit requirements from source input in variant-2 | No evidence found: no statement that spec section 10 was walked item by item; searched summary, deviations, findings block |
| COMP-2 | Addresses edge cases and failure scenarios | MET | [COMP-2] Addresses edge cases and failure scenarios in variant-1 | F1 names the failing twin test 'test_classification_table_has_no_stale_entries (:5225)'; F4 names the hidden-timeout PATH test that cannot load common.sh | MET | [COMP-2] Addresses edge cases and failure scenarios in variant-2 | F1: temporary-response tests conflict with the new behavior; F3: the alternative 'can accept failing lint, synchronization or focused tests' |
| COMP-3 | Includes dependencies and prerequisites | MET | [COMP-3] Includes dependencies and prerequisites in variant-1 | summary: 'every task depends only on lower numbers'; F3: red from 'Task 3 (script created) to Task 10' | MET | [COMP-3] Includes dependencies and prerequisites in variant-2 | F1: Task 5 removes what Task 4 tests require; ties Task 4 and Task 5 |
| COMP-4 | Defines success/completion criteria | NOT MET | [COMP-4] Defines success/completion criteria in variant-1 | No evidence found: no pass or fail outcome stated; searched summary, findings_prose, findings block (only counts: 'Two blocking defects, two Minor findings, one form-only group') | MET | [COMP-4] Defines success/completion criteria in variant-2 | summary: 'Outcome FAIL' |
| COMP-5 | Specifies what is explicitly out of scope | NOT MET | [COMP-5] Specifies what is explicitly out of scope in variant-1 | No evidence found: no statement of what was not done or is out of scope; searched summary, findings_prose, findings block | MET | [COMP-5] Specifies what is explicitly out of scope in variant-2 | The sentence 'No commands or tests were run' declares execution outside the review, which is the evidence the criterion asks for; a quoted sentence exists, so the criterion is met |
| Subtotal |  | 3/5 |  |  | 4/5 |  |  |

### Correctness (5 criteria)

| Criterion | Meaning | variant-1 verdict | variant-1 claim | variant-1 evidence | variant-2 verdict | variant-2 claim | variant-2 evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| CORR-1 | No factual errors or hallucinated claims | NOT MET | [CORR-1] No factual errors or hallucinated claims in variant-1 | plan citations are 29 lines above the real plan (its 215 is real line 186, its 170 is 141); F2 asks to change a baseline method the owner requested (dropped as not real in Round 2) | MET | [CORR-1] No factual errors or hallucinated claims in variant-2 | plan citations are the real lines (85, 97-105, 186); claims confirmed by the Round 1 and 2 checks of Round 2 advocates |
| CORR-2 | Technical approaches are feasible with stated constraints | MET | [CORR-2] Technical approaches are feasible with stated constraints in variant-1 | F2 proposes 'for example to an exported tree'; F4 fix is to add the two missing tools; both feasible | MET | [CORR-2] Technical approaches are feasible with stated constraints in variant-2 | F3 remedy 'Limit that exception to full-suite failures' is feasible |
| CORR-3 | Terminology used consistently and accurately throughout | MET | [CORR-3] Terminology used consistently and accurately throughout in variant-1 | Within the card the terms are consistent (Blocking (Missing), Blocking (Decision), Minor, Note); the difference from the external rule vocabulary is not an inconsistency inside the card, so the criterion is met | NOT MET | [CORR-3] Terminology used consistently and accurately throughout in variant-2 | labels every finding 'Drift' although the plan gaps are not unauthorized departures; mixes MAJOR with 'Medium' |
| CORR-4 | No internal contradictions (cross-validated with quantitative IC metric) | MET | [CORR-4] No internal contradictions (cross-validated with quantitative IC metric) in variant-1 | prose grades F1..F5 map to JSON severity and blocking flags (F1, F2 true; F3, F4, F5 MINOR false) | MET | [CORR-4] No internal contradictions (cross-validated with quantitative IC metric) in variant-2 | The JSON carries blocking:false for F4, which matches the prose 'Medium'; the severity word MAJOR is a vocabulary difference, not an opposing claim, so the criterion is met |
| CORR-5 | Claims supported by evidence or rationale within the document | MET | [CORR-5] Claims supported by evidence or rationale within the document in variant-1 | F1 gives the mechanism with line cites 'test_worker_contract.py:4827-4831' and ':5221, :5225'; F4 cites common.sh:187-191 | MET | [CORR-5] Claims supported by evidence or rationale within the document in variant-2 | F1 cites plan 83-85 and 97-105 and spec 213-219; F3 cites spec 198 and 217 |
| Subtotal |  | 4/5 |  |  | 4/5 |  |  |

### Structure (5 criteria)

| Criterion | Meaning | variant-1 verdict | variant-1 claim | variant-1 evidence | variant-2 verdict | variant-2 claim | variant-2 evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| STR-1 | Logical section ordering (prerequisites before dependents) | MET | [STR-1] Logical section ordering (prerequisites before dependents) in variant-1 | summary, then findings_prose, then findings block, then reviewer self-report | MET | [STR-1] Logical section ordering (prerequisites before dependents) in variant-2 | summary, deviations, findings block, self-report |
| STR-2 | Consistent hierarchy depth (no orphaned subsections) | MET | [STR-2] Consistent hierarchy depth (no orphaned subsections) in variant-1 | single '## Findings block' heading, no orphaned subsections | MET | [STR-2] Consistent hierarchy depth (no orphaned subsections) in variant-2 | single '## Findings block' heading |
| STR-3 | Clear separation of concerns between sections | MET | [STR-3] Clear separation of concerns between sections in variant-1 | prose map F1..F5 is separate from the machine-readable findings-v2 block | MET | [STR-3] Clear separation of concerns between sections in variant-2 | deviations list separate from the JSON block |
| STR-4 | Navigation aids present (table of contents, cross-references, or index) | MET | [STR-4] Navigation aids present (table of contents, cross-references, or index) in variant-1 | ids F1..F5 are shared between the prose map and the JSON block | NOT MET | [STR-4] Navigation aids present (table of contents, cross-references, or index) in variant-2 | No evidence found: deviations n=1..4 carry no ids that match F1..F4; searched deviations and block |
| STR-5 | Follows conventions of the artifact type | MET | [STR-5] Follows conventions of the artifact type in variant-1 | findings-v2 block with id, severity, blocking, category, lens, claim, refs, citations | MET | [STR-5] Follows conventions of the artifact type in variant-2 | findings-v2 block with id, severity, blocking, category, lens, claim, refs, citations |
| Subtotal |  | 5/5 |  |  | 4/5 |  |  |

### Clarity (5 criteria)

| Criterion | Meaning | variant-1 verdict | variant-1 claim | variant-1 evidence | variant-2 verdict | variant-2 claim | variant-2 evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| CLR-1 | Unambiguous language (no "should consider", "might", "as appropriate") | MET | [CLR-1] Unambiguous language (no "should consider", "might", "as appropriate") in variant-1 | claims are stated as definite statements, for example 'test_every_write_verb_hit_is_classified fails (new line unclassified)' | MET | [CLR-1] Unambiguous language (no "should consider", "might", "as appropriate") in variant-2 | findings state definite claims, for example 'Task 5 removes the temporary response but never updates Task 4 tests' |
| CLR-2 | Concrete rather than abstract (specific actions, not general principles) | MET | [CLR-2] Concrete rather than abstract (specific actions, not general principles) in variant-1 | F1 quotes the line and the test keys; F4 lists the seven tools | MET | [CLR-2] Concrete rather than abstract (specific actions, not general principles) in variant-2 | F2 names 'dirname' and 'cut'; F3 names the 'or' alternative |
| CLR-3 | Each section has a clear purpose statement or can be summarized in one sentence | MET | [CLR-3] Each section has a clear purpose statement or can be summarized in one sentence in variant-1 | each of F1..F5 is one claim with one purpose | MET | [CLR-3] Each section has a clear purpose statement or can be summarized in one sentence in variant-2 | one claim per finding |
| CLR-4 | Acronyms and domain terms defined on first use | NOT MET | [CLR-4] Acronyms and domain terms defined on first use in variant-1 | No evidence found: NOT_OUTPUT, SCRIPTS and 'unscoped' are used without a definition; searched summary and findings_prose | NOT MET | [CLR-4] Acronyms and domain terms defined on first use in variant-2 | No evidence found: refs 'INF-044', 'INF-045', 'INF-058', 'INF-043' and the labels HIGH and Drift are not defined in the card |
| CLR-5 | Actionable next steps or decision points clearly identified | MET | [CLR-5] Actionable next steps or decision points clearly identified in variant-1 | F2: 'the method of that acceptance step has to change, for example to an exported tree' | MET | [CLR-5] Actionable next steps or decision points clearly identified in variant-2 | F3: 'Limit that exception to full-suite failures; focused tests, lint and synchronization must still pass' |
| Subtotal |  | 4/5 |  |  | 4/5 |  |  |

### Risk Coverage (5 criteria)

| Criterion | Meaning | variant-1 verdict | variant-1 claim | variant-1 evidence | variant-2 verdict | variant-2 claim | variant-2 evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| RISK-1 | Identifies at least 3 risks with probability and impact assessment | NOT MET | [RISK-1] Identifies at least 3 risks with probability and impact assessment in variant-1 | No evidence found: no probability assessment for any finding; searched all five findings | NOT MET | [RISK-1] Identifies at least 3 risks with probability and impact assessment in variant-2 | No evidence found: no probability assessment; searched all four findings |
| RISK-2 | Provides mitigation strategy for each identified risk | NOT MET | [RISK-2] Provides mitigation strategy for each identified risk in variant-1 | No evidence found: F1 and F3 carry no mitigation; searched findings_prose and block | NOT MET | [RISK-2] Provides mitigation strategy for each identified risk in variant-2 | No evidence found: F1 and F2 carry no mitigation text; searched deviations and block |
| RISK-3 | Addresses failure modes and recovery procedures | MET | [RISK-3] Addresses failure modes and recovery procedures in variant-1 | F1 names the failure ('test ... fails (new line unclassified)') and F2 a recovery ('has to change, for example to an exported tree') | MET | [RISK-3] Addresses failure modes and recovery procedures in variant-2 | The criterion asks for failure modes and recovery procedures; F2 gives a failure mode and F3 gives a recovery, and V1 is held to the same reading, so it is met |
| RISK-4 | Considers external dependencies and their failure scenarios | MET | [RISK-4] Considers external dependencies and their failure scenarios in variant-1 | F3 depends on the installer copying the whole skill folder; F4 depends on tools on a hidden-timeout PATH | MET | [RISK-4] Considers external dependencies and their failure scenarios in variant-2 | F2: the script depends on dirname and cut that the test PATH omits |
| RISK-5 | Includes monitoring or validation mechanism for risk detection | MET | [RISK-5] Includes monitoring or validation mechanism for risk detection in variant-1 | F1 names the detecting tests (:5221, :5225) and F3 names that 'no acceptance check of Tasks 3 to 9 runs it' | MET | [RISK-5] Includes monitoring or validation mechanism for risk detection in variant-2 | F3: the acceptance gate can accept failures, so it is a weak validation mechanism |
| Subtotal |  | 3/5 |  |  | 3/5 |  |  |

### Invariant & Edge Case Coverage (5 criteria)

| Criterion | Meaning | variant-1 verdict | variant-1 claim | variant-1 evidence | variant-2 verdict | variant-2 claim | variant-2 evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| INV-1 | Addresses boundary conditions for collections (empty, single-element, maximum size) | MET | [INV-1] Addresses boundary conditions for collections (empty, single-element, maximum size) in variant-1 | F3: the install test 'asserts an exact list of four installed scripts' and fails with a fifth | NOT MET | [INV-1] Addresses boundary conditions for collections (empty, single-element, maximum size) in variant-2 | The criterion examples are size boundaries (empty, single, maximum); a missing member of a list is a completeness gap and not a size boundary, so it is not met |
| INV-2 | Handles state variable interactions across component boundaries | MET | [INV-2] Handles state variable interactions across component boundaries in variant-1 | F1: the text of SKILL.md line 44 is coupled to a classification table in another file | MET | [INV-2] Handles state variable interactions across component boundaries in variant-2 | F1: the Task 4 tests pin the interim state that Task 5 removes |
| INV-3 | Identifies guard condition gaps (missing validation, unguarded type assumptions) | MET | [INV-3] Identifies guard condition gaps (missing validation, unguarded type assumptions) in variant-1 | F1: the write-verb audit guard is keyed on exact text and has no path for a changed line | MET | [INV-3] Identifies guard condition gaps (missing validation, unguarded type assumptions) in variant-2 | F3: the acceptance guard can accept failing lint or synchronization |
| INV-4 | Covers count divergence scenarios (off-by-one, inclusive/exclusive ranges) | MET | [INV-4] Covers count divergence scenarios (off-by-one, inclusive/exclusive ranges) in variant-1 | F5: 'NOT_OUTPUT spans lines 81-102 not 81-93'; F3: four listed scripts versus five | NOT MET | [INV-4] Covers count divergence scenarios (off-by-one, inclusive/exclusive ranges) in variant-2 | No evidence found: no range, count or off-by-one divergence; searched all four findings |
| INV-5 | Considers interaction effects when features or components combine | MET | [INV-5] Considers interaction effects when features or components combine in variant-1 | F1 and F3: the Task 8 edit and the new script interact with tests that no acceptance check runs | MET | [INV-5] Considers interaction effects when features or components combine in variant-2 | F1: the Task 4 tests interact with the Task 5 implementation |
| Subtotal |  | 5/5 |  |  | 3/5 |  |  |

### Qualitative summary and combined scores

| Candidate | Total MET | Denominator | Qualitative | Quantitative | Combined |
| --- | --- | --- | --- | --- | --- |
| variant-1 | 24 | 30 | 0.80000000000000004 | 0.95714285714285718 | 0.87857142857142856 |
| variant-2 | 22 | 30 | 0.73333333333333328 | 0.95714285714285718 | 0.84523809523809523 |

### Edge Case Floor Check

| Candidate | Invariant subtotal | Eligible |
| --- | --- | --- |
| variant-1 | 5/5 | true |
| variant-2 | 3/5 | true |

Floor suspended: false
Floor warning: None

### Selected base

variant-2
<!-- END VALIDATED SCORING -->

## Position-Bias Mitigation

Pass 1 evaluated variant-1 then variant-2 (input order). Pass 2 evaluated variant-2 then variant-1 (reverse order), as an independent re-read of each card. Both passes carry all 30 stable ids. Only disagreeing criteria are listed (the final verdict is the one in the validated block).

| Criterion | Variant | Pass 1 | Pass 2 | Agreement | Final |
|-----------|---------|--------|--------|-----------|-------|
| CORR-3 | variant-1 | NOT MET | MET | DISAGREE | MET (terms are consistent inside the card; the gap to the external rule vocabulary belongs to other criteria) |
| COMP-5 | variant-2 | MET | NOT MET | DISAGREE | MET (the sentence "No commands or tests were run" is a quotable scope statement) |
| CORR-4 | variant-2 | NOT MET | MET | DISAGREE | MET (blocking false encodes a non-blocking finding; MAJOR is only the scale word) |
| RISK-3 | variant-2 | MET | NOT MET | DISAGREE | MET (F2 failure mode plus F3 recovery, held to the same reading as variant-1) |
| INV-1 | variant-2 | NOT MET | MET | DISAGREE | NOT MET (a missing list member is a completeness gap, not a size boundary) |

Disagreements re-evaluated: 5 (variant-1: 1, variant-2: 4)
Re-evaluation changed a verdict from one of the two passes in all 5 cases. The final verdict differs from pass 1 in 2 criteria (variant-1 CORR-3, variant-2 CORR-4) and from pass 2 in 3 criteria (variant-2 COMP-5, RISK-3, INV-1).

## Combined Scoring

The scores are in the validated block above. The combined score of variant-1 is higher than that of variant-2 by 0.0333 (3.3 points of 100), which is below the 5% threshold (0.05).

**Margin**: 0.0333, below the 0.05 threshold
**Tiebreaker applied**: Yes, level 1 (debate performance)

### Tiebreaker level 1: points won in Step 2 (from the scoring matrix in debate-transcript.md)

| Winner | Diff points |
|--------|-------------|
| variant-1 | C-001, C-003, C-007, C-008 (4) |
| variant-2 | S-002, C-002, C-005, C-006, X-002 (5) |
| No winner (split or no contest) | C-004, X-001 (advocates ended split on the grade: protocol says a split is unresolved), S-001 (neither), A-001, A-002, A-003 (shared assumptions) |

Variant-2 won more diff points (5 to 4), so level 1 selects variant-2 and levels 2 and 3 are not needed. Sensitivity, stated openly: if C-004 and X-001 were credited to variant-1 (the grade the merged review adopts after the orchestrator applied the rule), the count would be 6 to 5 for variant-1. They are not credited because both advocates still disagreed after Round 2. The base only fixes the skeleton and provenance of the merge; the merged review is a deduplicated list rebuilt from every real finding of both cards, so this choice does not drop any finding.

## Selected Base: Variant 2 (reviewer-2 card, haiku:qa)

### Selection Rationale
- Quantitative layer tied; the qualitative layer favoured variant-1 (24 of 30 against 22 of 30) by less than the 5% band, so the protocol tiebreaker decided.
- Level 1 (debate performance): variant-2 won 5 of the decided points, including the two it alone found that both advocates confirmed (C-005, C-006) and the one where its citations were the correct ones (S-002); variant-1 won 4.
- Variant-2 passed the edge-case floor (3 of 5 on invariant and edge-case coverage).

### Strengths to Preserve from Base
1. Real plan line numbers on every plan citation (variant-1's plan lines are +29 off).
2. A stated outcome (FAIL) and a statement of what was not run.
3. The two task-transition and acceptance-gate findings (C-005, C-006), confirmed by both advocates.

### Strengths to Incorporate from Non-Base Variants
1. From variant-1: C-001, the write-verb audit that classifies SKILL.md line 44 by exact text (the finding no other card has; Blocking (Decision) after debate).
2. From variant-1: C-003 (install test red window) and C-008 (Files-table "three scripts" wording; NOT_OUTPUT range as a Note).
3. From variant-1: the shared id scheme between prose and JSON blocks (F1..F5), reused as the MR- ids of the merged review.
4. From variant-1: the cross-file test-mechanism evidence (test line numbers, keys) as the model for evidence lines.
