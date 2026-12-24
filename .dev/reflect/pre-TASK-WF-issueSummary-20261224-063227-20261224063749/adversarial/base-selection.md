# Base selection

## Quantitative Scoring (50% weight)

| Metric | Weight | haiku:analyzer | opus:qa | Basis |
|---|---|---|---|---|
| Requirement coverage | 0.30 | 1.0 | 1.0 | no formal ids in the source; topic match on the three issue items |
| Internal consistency | 0.25 | 0.9 | 1.0 | card 1 coverage line names 2 blocking gaps while it carries 3 Blocking findings |
| Specificity | 0.15 | 1.0 | 1.0 | no vague wording in either |
| Dependency completeness | 0.15 | 1.0 | 1.0 | no unresolved internal references |
| Section coverage | 0.15 | 1.0 | 1.0 | same top-level keys |
| Total | | 0.975 | 1.0 | |

<!-- BEGIN VALIDATED SCORING -->
## Validated qualitative scoring

### Completeness (5 criteria)

| Criterion | Meaning | haiku:analyzer verdict | haiku:analyzer claim | haiku:analyzer evidence | opus:qa verdict | opus:qa claim | opus:qa evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| COMP-1 | Covers all explicit requirements from source input | MET | Requirement coverage assessed | "11 requirements; 9 fully covered, 2 with blocking gaps" | MET | Requirement coverage mapped to tasks | "INF-001 to INF-011 all have a matching task." |
| COMP-2 | Addresses edge cases and failure scenarios | MET | Failure scenarios addressed | "payload with the same prefix cut before its second dot" | MET | Failure scenarios addressed | "on a damaged summary that writes a valid header around the broken file" |
| COMP-3 | Includes dependencies and prerequisites | NOT MET | Little on dependencies or prerequisites | No evidence found | MET | Dependencies noted | "the other three files defer to it; update plugin copies." |
| COMP-4 | Defines success/completion criteria | NOT MET | No overall completion criteria for passing | No evidence found | NOT MET | No overall completion criteria for passing | No evidence found |
| COMP-5 | Specifies what is explicitly out of scope | NOT MET | No out-of-scope statement | No evidence found | NOT MET | No out-of-scope statement | No evidence found |
| Subtotal |  | 2/5 |  |  | 3/5 |  |  |

### Correctness (5 criteria)

| Criterion | Meaning | haiku:analyzer verdict | haiku:analyzer claim | haiku:analyzer evidence | opus:qa verdict | opus:qa claim | opus:qa evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| CORR-1 | No factual errors or hallucinated claims | MET | Claims cite files, none shown false | "tests/vcs/test_stage_plan_bulky_evidence.py:97-99" | NOT MET | One claim was wrong | F4 "Only URL-safe base64 over the cap is affected"; conceded in debate |
| CORR-2 | Technical approaches are feasible with stated constraints | MET | Proposed fixes are feasible | "Replace that fixture with a complete valid summary" | MET | Proposed fixes are feasible | "Add options after --owner; list the test in Task 3." |
| CORR-3 | Terminology used consistently and accurately throughout | MET | Terminology consistent | Uses "summary", "header", "fallback", "prefix" consistently | MET | Terminology consistent | Uses "header", "fixture", "capture" consistently across F1, F3, Q1 |
| CORR-4 | No internal contradictions (cross-validated with quantitative IC metric) | NOT MET | Coverage line disagrees with findings | coverage names 2 blocking gaps; F3 is a third Blocking finding | MET | No internal contradictions | F3 "capturing without the two options" agrees with Q1 recapture |
| CORR-5 | Claims supported by evidence or rationale within the document | MET | Claims backed by evidence | "(plan:55; cli.py:288-290)" | MET | Claims backed by evidence | "+ and / end a run (secrets.py:64)" |
| Subtotal |  | 4/5 |  |  | 4/5 |  |  |

### Structure (5 criteria)

| Criterion | Meaning | haiku:analyzer verdict | haiku:analyzer claim | haiku:analyzer evidence | opus:qa verdict | opus:qa claim | opus:qa evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| STR-1 | Logical section ordering (prerequisites before dependents) | MET | Ordered by severity, verdict first | "verdict: FAIL" then findings, blocking F1-F3 first | MET | Ordered by severity, verdict first | "verdict: FAIL" then findings, blocking F1-F3 first |
| STR-2 | Consistent hierarchy depth (no orphaned subsections) | MET | Flat consistent hierarchy | Every finding uses "{id, ruling, grade, claim}" shape | MET | Flat consistent hierarchy | Every finding uses "{id, ruling, grade, claim, fix}" shape |
| STR-3 | Clear separation of concerns between sections | MET | Fields separate distinct concerns | Separate "claim", "fix", "grade", "coverage" fields | MET | Fields separate distinct concerns | Separate "claim", "fix", "grade", "coverage" fields |
| STR-4 | Navigation aids present (table of contents, cross-references, or index) | MET | Finding ids present | "id: F1" through "id: F8" | MET | Finding ids and cross-references present | "id: F1" ... "id: Q2"; "list the test in Task 3" |
| STR-5 | Follows conventions of the artifact type | MET | Follows review card format | "persona", "verdict", "findings", "coverage" | MET | Follows review card format | "persona", "verdict", "findings", "coverage" |
| Subtotal |  | 5/5 |  |  | 5/5 |  |  |

### Clarity (5 criteria)

| Criterion | Meaning | haiku:analyzer verdict | haiku:analyzer claim | haiku:analyzer evidence | opus:qa verdict | opus:qa claim | opus:qa evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| CLR-1 | Unambiguous language (no "should consider", "might", "as appropriate") | MET | Language is direct | "Carry from the earliest eligible prefix" | MET | Language is direct | "Cut at the earliest uncovered eyJ" |
| CLR-2 | Concrete rather than abstract (specific actions, not general principles) | MET | Concrete actions given | "test a payload with the same prefix cut before its second dot" | MET | Concrete actions given | "One refused row per sign and per always-checked name." |
| CLR-3 | Each section has a clear purpose statement or can be summarized in one sentence | MET | Each finding summarizable in one sentence | "Reuse stops after the fallback" | MET | Each finding summarizable in one sentence | "Only sanitize calls _pieces (secrets.py:207)." |
| CLR-4 | Acronyms and domain terms defined on first use | NOT MET | Terms left undefined | No evidence found | NOT MET | Terms like H1 and INF undefined | "H1 is never repaired by move or copy" |
| CLR-5 | Actionable next steps or decision points clearly identified | MET | Actionable fixes identified | "Document it and require the fallback at once." | MET | Actionable fixes identified | "Task 1 changes the fixture to a valid summary." |
| Subtotal |  | 4/5 |  |  | 4/5 |  |  |

### Risk Coverage (5 criteria)

| Criterion | Meaning | haiku:analyzer verdict | haiku:analyzer claim | haiku:analyzer evidence | opus:qa verdict | opus:qa claim | opus:qa evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| RISK-1 | Identifies at least 3 risks with probability and impact assessment | NOT MET | No probability assessment of risks | No evidence found | NOT MET | No probability assessment of risks | No evidence found |
| RISK-2 | Provides mitigation strategy for each identified risk | NOT MET | Some findings lack mitigation | F4 "true, not exhaustive" and F7 carry no fix | NOT MET | Several findings lack mitigation | F7 and F8 carry no "fix" |
| RISK-3 | Addresses failure modes and recovery procedures | MET | Recovery for damaged summaries addressed | "Say a fresh capture without reuse options" | MET | Recovery procedure for damaged summaries | "only by capturing the original command again" |
| RISK-4 | Considers external dependencies and their failure scenarios | NOT MET | No external dependency failures | No evidence found | NOT MET | No external dependency failures | No evidence found |
| RISK-5 | Includes monitoring or validation mechanism for risk detection | MET | Tests proposed to detect risks | "test a payload with the same prefix cut before its second dot" | MET | Tests proposed to detect risks | "require eyJ payloads in the tests" |
| Subtotal |  | 2/5 |  |  | 2/5 |  |  |

### Invariant & Edge Case Coverage (5 criteria)

| Criterion | Meaning | haiku:analyzer verdict | haiku:analyzer claim | haiku:analyzer evidence | opus:qa verdict | opus:qa claim | opus:qa evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| INV-1 | Addresses boundary conditions for collections (empty, single-element, maximum size) | NOT MET | No collection boundary condition examined | No evidence found | MET | Size-cap boundary considered | "Only URL-safe base64 over the cap is affected" |
| INV-2 | Handles state variable interactions across component boundaries | MET | Cross-component state interaction covered | "leaves a damaged summary unchanged when its saved-copy pointer survives" | MET | Cross-component state interaction covered | "a named rerun is reused and never rewrites the file" |
| INV-3 | Identifies guard condition gaps (missing validation, unguarded type assumptions) | MET | Validation gaps identified | "Mention planning-name exemptions in the limit." | MET | Validation gaps identified | "A planning-style name is never checked" |
| INV-4 | Covers count divergence scenarios (off-by-one, inclusive/exclusive ranges) | NOT MET | No count or range divergence | No evidence found | NOT MET | No count or range divergence | No evidence found |
| INV-5 | Considers interaction effects when features or components combine | MET | Feature interaction effects covered | "Reuse stops after the fallback" | MET | Feature interaction effects covered | "writes a valid header around the broken file, so the check passes" |
| Subtotal |  | 3/5 |  |  | 4/5 |  |  |

### Qualitative summary and combined scores

| Candidate | Total MET | Denominator | Qualitative | Quantitative | Combined |
| --- | --- | --- | --- | --- | --- |
| haiku:analyzer | 20 | 30 | 0.66666666666666663 | 0.97499999999999998 | 0.8208333333333333 |
| opus:qa | 22 | 30 | 0.73333333333333328 | 1 | 0.8666666666666667 |

### Edge Case Floor Check

| Candidate | Invariant subtotal | Eligible |
| --- | --- | --- |
| haiku:analyzer | 3/5 | true |
| opus:qa | 4/5 | true |

Floor suspended: false
Floor warning: None

### Selected base

opus:qa
<!-- END VALIDATED SCORING -->

## Position-Bias Mitigation

Weakened. Pass 2 (reverse order) was run by a separate sonnet scorer (scoring-pass2.json). Pass 1 was done by the orchestrator AFTER reading pass 2, as a review of those rows with two changes (opus:qa CORR-1, haiku:analyzer CORR-4), so it is not an independent pass. Both changes are reconciled to NOT MET.

## Margin and tiebreaker

Margin 0.046, under 0.05, so the tiebreaker applies (level 1, debate points won): variant 2 won S-001, C-002, C-010, C-011 (4); variant 1 won C-004, X-001 (2).

## Selected Base: Variant 2 (opus:qa)

Strengths to keep: Q1 and Q2, the eyJ-payload tests for F2, the URL-safe-free evidence for F3 to F6.
Strengths to take from variant 1: F4 graded Note; F6 fix (require the fallback at once).
