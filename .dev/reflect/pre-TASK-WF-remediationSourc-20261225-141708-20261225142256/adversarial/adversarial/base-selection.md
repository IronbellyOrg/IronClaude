# Base Selection Report

Candidates, in input order: `reviewer-1-card` (Variant 1, the analyzer card) and `reviewer-2-card` (Variant 2, the qa card).

## Quantitative Scoring (50% weight)

Computed by `quant.py` in this folder from the card text only; output in `quant.json`.

| Metric | Weight | Variant 1 | Variant 2 |
|--------|--------|-----------|-----------|
| requirement_coverage | 0.30 | 0.2 (2 of the 10 requirement ids named: REQ-1853007, REQ-1853008) | 0.3 (3 of 10: REQ-1853001, REQ-1853007, REQ-1853008) |
| internal_consistency | 0.25 | 1.0 (no contradiction inside the card) | 1.0 (no contradiction inside the card) |
| specificity_ratio | 0.15 | 1.0 (82 numeric tokens, 0 vague words) | 1.0 (56 numeric tokens, 0 vague words) |
| dependency_completeness | 0.15 | 1.0 (every finding id used in the prose is defined in the block) | 1.0 (no unresolved internal reference) |
| section_coverage | 0.15 | 1.0 (1 H2 heading; the maximum is 1) | 1.0 (1 H2 heading) |
| quant_score | | 0.76 | 0.79 |

Limit of this layer: requirement coverage counts requirement ids named in a card. A review card names only the requirements its findings touch, so the figure is low for both and says little about review quality.

<!-- BEGIN VALIDATED SCORING -->
## Validated qualitative scoring

### Completeness (5 criteria)

| Criterion | Meaning | reviewer-1-card verdict | reviewer-1-card claim | reviewer-1-card evidence | reviewer-2-card verdict | reviewer-2-card claim | reviewer-2-card evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| COMP-1 | Covers all explicit requirements from source input | NOT MET | Covers all explicit requirements from source input is not met in reviewer-1-card | No evidence found — the card has no finding on requirements line 104 (path forms of the worktree rows); its advocate conceded the miss in Round 1 Concessions | NOT MET | Covers all explicit requirements from source input is not met in reviewer-2-card | No evidence found — the card has no finding on the timing requirement of requirements line 77 (the size cutoff); its advocate conceded the miss in Round 1 Concessions |
| COMP-2 | Addresses edge cases and failure scenarios | MET | Addresses edge cases and failure scenarios is met in reviewer-1-card | F2: 'A slow new branch would still pass (spec line 77)' | MET | Addresses edge cases and failure scenarios is met in reviewer-2-card | Finding 2: 'lines 94-95 can pass without exercising the remaining rows with paths' |
| COMP-3 | Includes dependencies and prerequisites | MET | Includes dependencies and prerequisites is met in reviewer-1-card | F3: 'Task 6 depends only on Task 4 (line 162), but its test run (line 170) includes worktree guard tests that pass only after Task 5' | NOT MET | Includes dependencies and prerequisites is not met in reviewer-2-card | No evidence found — searched sections: status table, Findings 1 and 2, Checked and found sound, Findings block |
| COMP-4 | Defines success/completion criteria | MET | Defines success/completion criteria is met in reviewer-1-card | F2: 'Fix: stay under the limit, for example 3,000 repeats (48,019 bytes)' | MET | Defines success/completion criteria is met in reviewer-2-card | Finding 2: 'Require both executable forms across the eligible blocked worktree rows.' |
| COMP-5 | Specifies what is explicitly out of scope | MET | Specifies what is explicitly out of scope is met in reviewer-1-card | 'Checked and sound (by reading; nothing run)' states that running anything was outside the review; terse but explicit | MET | Specifies what is explicitly out of scope is met in reviewer-2-card | 'No commands or tests were run, and no files were changed. Runtime results remain unverified.' |
| Subtotal |  | 4/5 |  |  | 3/5 |  |  |

### Correctness (5 criteria)

| Criterion | Meaning | reviewer-1-card verdict | reviewer-1-card claim | reviewer-1-card evidence | reviewer-2-card verdict | reviewer-2-card claim | reviewer-2-card evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| CORR-1 | No factual errors or hallucinated claims | MET | No factual errors or hallucinated claims is met in reviewer-1-card | Byte counts 80,019, 108,019 and 69,019 and guard lines 537-538 were recomputed and re-read by both advocates (round-1.md) and found right | MET | No factual errors or hallucinated claims is met in reviewer-2-card | Its two findings were re-read by both advocates and hold as facts (round-1.md: plan lines 82-87 and 94-96, requirements line 104, test lines 90-106); only the grade of finding 2 was disputed |
| CORR-2 | Technical approaches are feasible with stated constraints | MET | Technical approaches are feasible with stated constraints is met in reviewer-1-card | F2 fix '3,000 repeats (48,019 bytes)' is under the 65,536 limit it cites | MET | Technical approaches are feasible with stated constraints is met in reviewer-2-card | Finding 1: 'Separate newly failing rows from rows that already pass.' |
| CORR-3 | Terminology used consistently and accurately throughout | NOT MET | Terminology used consistently and accurately throughout is not met in reviewer-1-card | No evidence found — prose calls F3 and F4 'Medium' while the Findings block labels them 'MAJOR'; searched F3, F4 and the block | MET | Terminology used consistently and accurately throughout is met in reviewer-2-card | 'Blocking (Decision)' and 'Blocking (Missing)' are used the same way in the prose and in the Findings block claims |
| CORR-4 | No internal contradictions (cross-validated with quantitative IC metric) | MET | No internal contradictions is met in reviewer-1-card | Step 1 contradiction scan found none inside the card (diff-analysis.md lists only the cross-card X-001) | MET | No internal contradictions is met in reviewer-2-card | Step 1 contradiction scan found none inside the card (diff-analysis.md lists only the cross-card X-001) |
| CORR-5 | Claims supported by evidence or rationale within the document | MET | Claims supported by evidence or rationale within the document is met in reviewer-1-card | Each finding cites lines, e.g. F1 'tests/hooks/test_launch_level_guard_worker.py:93-96' and F2 'launch-level-guard.sh:537-538' | MET | Claims supported by evidence or rationale within the document is met in reviewer-2-card | Finding 1 cites 'tests/hooks/test_launch_level_guard_worker.py:90-106' and plan lines 44, 46-50 and 72 |
| Subtotal |  | 4/5 |  |  | 5/5 |  |  |

### Structure (5 criteria)

| Criterion | Meaning | reviewer-1-card verdict | reviewer-1-card claim | reviewer-1-card evidence | reviewer-2-card verdict | reviewer-2-card claim | reviewer-2-card evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| STR-1 | Logical section ordering (prerequisites before dependents) | MET | Logical section ordering is met in reviewer-1-card | Verdict line, then findings F1 to F4 by severity, then 'Checked and sound', then '## Findings block' | MET | Logical section ordering is met in reviewer-2-card | Status table, input paths, findings, 'Checked and found sound', then '## Findings block' |
| STR-2 | Consistent hierarchy depth (no orphaned subsections) | MET | Consistent hierarchy depth (no orphaned subsections) is met in reviewer-1-card | One H2 ('## Findings block'); findings are bold labels at one level, no orphaned subsection | NOT MET | Consistent hierarchy depth (no orphaned subsections) is not met in reviewer-2-card | No evidence found — '### Findings' and '### Checked and found sound' are H3 headings with no H2 parent; searched all headings |
| STR-3 | Clear separation of concerns between sections | MET | Clear separation of concerns between sections is met in reviewer-1-card | Findings, the 'Checked and sound' list and the machine block are separate parts | MET | Clear separation of concerns between sections is met in reviewer-2-card | Findings, the 'Checked and found sound' paragraph and the machine block are separate parts |
| STR-4 | Navigation aids present (table of contents, cross-references, or index) | MET | Navigation aids present is met in reviewer-1-card | Finding ids F1 to F4 are used in the prose and again in the Findings block | MET | Navigation aids present is met in reviewer-2-card | The status table names the verdict and the next step; 'the second finding' cross-refers to finding 2 |
| STR-5 | Follows conventions of the artifact type | MET | Follows conventions of the artifact type is met in reviewer-1-card | The findings-v2 block parsed as valid on first parse (panel/notes.md: 2 of 2) and the card ends with reviewer_model_self_report | MET | Follows conventions of the artifact type is met in reviewer-2-card | The findings-v2 block parsed as valid on first parse (panel/notes.md: 2 of 2) and the card ends with reviewer_model_self_report |
| Subtotal |  | 5/5 |  |  | 4/5 |  |  |

### Clarity (5 criteria)

| Criterion | Meaning | reviewer-1-card verdict | reviewer-1-card claim | reviewer-1-card evidence | reviewer-2-card verdict | reviewer-2-card claim | reviewer-2-card evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| CLR-1 | Unambiguous language (no "should consider", "might", "as appropriate") | NOT MET | Unambiguous language is not met in reviewer-1-card | No evidence found — the hedge 'I could trace' and the either-or fix of F4 remain; searched F4 and Checked and sound | NOT MET | Unambiguous language is not met in reviewer-2-card | No evidence found — 'eligible blocked worktree rows' leaves 'eligible' undefined; searched finding 2 and the block |
| CLR-2 | Concrete rather than abstract (specific actions, not general principles) | MET | Concrete rather than abstract is met in reviewer-1-card | F2: '`orca-ide status ` repeated 5,000 times, is 80,019 bytes' | MET | Concrete rather than abstract is met in reviewer-2-card | Finding 2: 'Plan lines 82-87 only replace the name in existing rows and add one direct path example' |
| CLR-3 | Each section has a clear purpose statement or can be summarized in one sentence | MET | Each section has a clear purpose is met in reviewer-1-card | Each finding opens with a one-line statement, e.g. 'F1. Blocking (Decision): an acceptance line cannot be met.' | MET | Each section has a clear purpose is met in reviewer-2-card | Each finding opens with a bold one-sentence statement of the defect |
| CLR-4 | Acronyms and domain terms defined on first use | NOT MET | Acronyms and domain terms defined on first use is not met in reviewer-1-card | No evidence found — 'BIG cutoff' and 'bound worker' are used without definition; searched F1, F2 and the block | NOT MET | Acronyms and domain terms defined on first use is not met in reviewer-2-card | No evidence found — 'path form', 'two-form helper' and 'Orca name' are used without definition; searched findings 1 and 2 |
| CLR-5 | Actionable next steps or decision points clearly identified | MET | Actionable next steps or decision points clearly identified is met in reviewer-1-card | Every finding ends with a fix line, e.g. F3 'Add Task 5.' | MET | Actionable next steps or decision points clearly identified is met in reviewer-2-card | Status table NEXT row: 'Correct the fail-first acceptance check and complete the worktree guard’s path-form test coverage.' |
| Subtotal |  | 3/5 |  |  | 3/5 |  |  |

### Risk Coverage (5 criteria)

| Criterion | Meaning | reviewer-1-card verdict | reviewer-1-card claim | reviewer-1-card evidence | reviewer-2-card verdict | reviewer-2-card claim | reviewer-2-card evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| RISK-1 | Identifies at least 3 risks with probability and impact assessment | NOT MET | Identifies at least 3 risks with probability and impact assessment is not met in reviewer-1-card | No evidence found — searched sections: verdict line, F1 to F4, Checked and sound, Findings block | NOT MET | Identifies at least 3 risks with probability and impact assessment is not met in reviewer-2-card | No evidence found — searched sections: status table, Findings 1 and 2, Checked and found sound, Findings block |
| RISK-2 | Provides mitigation strategy for each identified risk | MET | Provides mitigation strategy for each identified risk is met in reviewer-1-card | F1 'Fix: take the timing list out', F2 'Fix: stay under the limit', F3 'Add Task 5', F4 'Fix them or record a follow-up' | MET | Provides mitigation strategy for each identified risk is met in reviewer-2-card | Finding 1 ends 'Separate newly failing rows from rows that already pass'; finding 2 ends 'Require both executable forms' |
| RISK-3 | Addresses failure modes and recovery procedures | NOT MET | Addresses failure modes and recovery procedures is not met in reviewer-1-card | No evidence found — F2 names a failure mode but no recovery procedure; searched F1 to F4 | NOT MET | Addresses failure modes and recovery procedures is not met in reviewer-2-card | No evidence found — searched sections: status table, Findings 1 and 2, Checked and found sound, Findings block |
| RISK-4 | Considers external dependencies and their failure scenarios | NOT MET | Considers external dependencies and their failure scenarios is not met in reviewer-1-card | No evidence found — searched sections: verdict line, F1 to F4, Checked and sound, Findings block | NOT MET | Considers external dependencies and their failure scenarios is not met in reviewer-2-card | No evidence found — searched sections: status table, Findings 1 and 2, Checked and found sound, Findings block |
| RISK-5 | Includes monitoring or validation mechanism for risk detection | MET | Includes monitoring or validation mechanism for risk detection is met in reviewer-1-card | F2 is about the detection mechanism itself: 'The new timing row never times the new code' | MET | Includes monitoring or validation mechanism for risk detection is met in reviewer-2-card | Finding 1 is about the detection evidence itself: 'Source lines 50 and 77 require saved fail-first evidence and timing coverage, not a false claim that timing rows were allowed' |
| Subtotal |  | 2/5 |  |  | 2/5 |  |  |

### Invariant & Edge Case Coverage (5 criteria)

| Criterion | Meaning | reviewer-1-card verdict | reviewer-1-card claim | reviewer-1-card evidence | reviewer-2-card verdict | reviewer-2-card claim | reviewer-2-card evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| INV-1 | Addresses boundary conditions for collections (empty, single-element, maximum size) | MET | Addresses boundary conditions for collections (empty, single-element, maximum size) is met in reviewer-1-card | F2: 'The guard refuses commands over 65,536 bytes without checking anything else' (maximum-size boundary) | NOT MET | Addresses boundary conditions for collections (empty, single-element, maximum size) is not met in reviewer-2-card | No evidence found — searched sections: status table, Findings 1 and 2, Checked and found sound, Findings block |
| INV-2 | Handles state variable interactions across component boundaries | MET | Handles state variable interactions across component boundaries is met in reviewer-1-card | F3: the Task 6 run 'includes worktree guard tests that pass only after Task 5' (state carried across tasks) | NOT MET | Handles state variable interactions across component boundaries is not met in reviewer-2-card | No evidence found — the helper remark is a coverage gap between tasks, not a state interaction; searched findings 1 and 2 |
| INV-3 | Identifies guard condition gaps (missing validation, unguarded type assumptions) | MET | Identifies guard condition gaps is met in reviewer-1-card | F2: the size check at 'launch-level-guard.sh:537-538' pre-empts the word scan | MET | Identifies guard condition gaps is met in reviewer-2-card | Finding 1: 'The existing timing rows retain a forbidden Git push when the Orca name changes, so those assertions already pass' |
| INV-4 | Covers count divergence scenarios (off-by-one, inclusive/exclusive ranges) | MET | Covers count divergence scenarios is met in reviewer-1-card | F2: '5,000 times, is 80,019 bytes' against '3,000 repeats (48,019 bytes)' | NOT MET | Covers count divergence scenarios is not met in reviewer-2-card | No evidence found — searched sections: status table, Findings 1 and 2, Checked and found sound, Findings block |
| INV-5 | Considers interaction effects when features or components combine | MET | Considers interaction effects when features or components combine is met in reviewer-1-card | F2: 'The path form skips all four' (path form combined with the size limit) | NOT MET | Considers interaction effects when features or components combine is not met in reviewer-2-card | No evidence found — searched sections: status table, Findings 1 and 2, Checked and found sound, Findings block |
| Subtotal |  | 5/5 |  |  | 1/5 |  |  |

### Qualitative summary and combined scores

| Candidate | Total MET | Denominator | Qualitative | Quantitative | Combined |
| --- | --- | --- | --- | --- | --- |
| reviewer-1-card | 23 | 30 | 0.76666666666666672 | 0.76000000000000001 | 0.76333333333333342 |
| reviewer-2-card | 18 | 30 | 0.59999999999999998 | 0.79000000000000004 | 0.69500000000000006 |

### Edge Case Floor Check

| Candidate | Invariant subtotal | Eligible |
| --- | --- | --- |
| reviewer-1-card | 5/5 | true |
| reviewer-2-card | 1/5 | true |

Floor suspended: false
Floor warning: None

### Selected base

reviewer-1-card
<!-- END VALIDATED SCORING -->

## Position-Bias Mitigation

Pass 1 read the cards in input order, pass 2 in reverse order. Rows where the passes differed:

| Criterion | Variant | Pass 1 | Pass 2 | Agreement | Final |
|-----------|---------|--------|--------|-----------|-------|
| COMP-5 | 1 | MET | NOT MET | DISAGREE | MET |
| CLR-1 | 1 | NOT MET | MET | DISAGREE | NOT MET |
| RISK-3 | 1 | MET | NOT MET | DISAGREE | NOT MET |
| INV-2 | 2 | MET | NOT MET | DISAGREE | NOT MET |

Disagreements re-evaluated: 4
Final verdicts changed (against pass 1): 2

Both passes were made by the debate coordinator (one evaluator), so the two passes are not independent judges; the re-evaluation evidence is in `scoring-record.json`.

## Margin and Tiebreaker

- Margin between the two combined scores: 6.8 points of 100 (above the 5% threshold).
- Tiebreaker applied: No.
- Debate performance, for the record: Variant 1's handling was followed on C-002, C-004, C-005 and X-001 and on the grade of C-003; Variant 2's on the C-003 finding and the C-001 repair wording; four points went to both.
- Scoring record validation: `validate_scoring.py scoring-record.json --candidates candidate-inputs.json --report base-selection.md`, exit 0, output saved as `validated-scoring.json`.

## Selection Rationale

Variant 1 is the base. It holds both blocking findings the debate confirmed (the fail-first check that cannot be met, and the timing row that is too large to reach the new code) and two of the three Medium findings, with line references and byte counts that both advocates and the fault-finder recomputed. Variant 2 holds one confirmed blocker and one finding whose grade its own advocate lowered to Medium.

### Strengths to Preserve from Base
1. F2 (size cutoff) with its byte counts and the guard lines 537-538.
2. F3 (Task 6 dependency) and F4 (stale lines of the technical reference), both Medium.
3. The specific "Checked and sound" list.

### Strengths to Incorporate from Non-Base Variants
1. From Variant 2, finding 2: the path-form coverage gap of Task 2 (requirements line 104 against plan lines 82-87 and 93-96), carried as Medium.
2. From Variant 2, finding 1: the repair wording "separate newly failing rows from rows that already pass", and the wider test citation (lines 90-106).
3. From Variant 2: the plain sentence that nothing was run, and the requirement ids REQ-1853008 and REQ-1853001 on the findings they touch.
