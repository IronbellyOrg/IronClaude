# Base Selection

## Quantitative Scoring (50% weight)

| Metric | Weight | Variant 1 | Variant 2 | How it was counted |
|---|---|---|---|---|
| Requirement coverage (RC) | 0.30 | 7/19 = 0.3684 | 1/19 = 0.0526 | Requirement ids of the 19 in `source.md` that the card names in a finding (Variant 1: 006, 010, 012, 013, 016, 017, 018; Variant 2: 018) |
| Internal consistency (IC) | 0.25 | 1 - 1/45 = 0.9778 | 1 - 0/8 = 1.0000 | Contradictions inside the card over its scorable claims (Variant 1: it says it read plan lines 130-219 and cites lines 73 to 277) |
| Specificity ratio (SR) | 0.15 | 50/52 = 0.9615 | 12/13 = 0.9231 | Concrete statements over concrete plus vague statements |
| Dependency completeness (DC) | 0.15 | 1.0000 | 1.0000 | Internal references that resolve (every F-number named exists) |
| Section coverage (SC) | 0.15 | 4/4 = 1.0000 | 4/4 = 1.0000 | Second-level sections over the larger count |
| quant_score | | 0.7992 | 0.7043 | weighted sum |

The claim and statement counts for IC and SR are the evaluator's counts of the card text, not the output of a program.

## Qualitative Scoring (50% weight): additive binary rubric

<!-- BEGIN VALIDATED SCORING -->
## Validated qualitative scoring

### Completeness (5 criteria)

| Criterion | Meaning | variant-1-original verdict | variant-1-original claim | variant-1-original evidence | variant-2-original verdict | variant-2-original claim | variant-2-original evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| COMP-1 | Covers all explicit requirements from source input | NOT MET | Covers all explicit requirements from source input is not met in variant-1-original | No evidence found — searched sections Verdict, What I checked, Findings, Findings block: seven requirement ids are named (006, 010, 012, 013, 016, 017, 018) and there is no per-requirement account | NOT MET | Covers all explicit requirements from source input is not met in variant-2-original | No evidence found — searched sections Verdict, What I checked, Findings, Findings block: coverage is claimed but not shown, and the Variant 2 advocate conceded in round 2 that the check for REQ-1442012 was missed |
| COMP-2 | Addresses edge cases and failure scenarios | MET | Addresses edge cases and failure scenarios is met in variant-1-original | F1: 'items from one week reach the 7-day age on different days' | MET | Addresses edge cases and failure scenarios is met in variant-2-original | 'when direct removal is refused ... the preceding probe only tests whether direct removal succeeds' |
| COMP-3 | Includes dependencies and prerequisites | MET | Includes dependencies and prerequisites is met in variant-1-original | F5: 'Task 8 needs git behaviour that Task 7 never observes.' | MET | Includes dependencies and prerequisites is met in variant-2-original | 'Add a probe case ... before the implementation task relies on it.' |
| COMP-4 | Defines success/completion criteria | NOT MET | Defines success/completion criteria is not met in variant-1-original | No evidence found — searched sections Verdict, What I checked, Findings, Findings block: only F4 states what the corrected plan must satisfy; the Variant 1 advocate conceded the missing repairs in round 2 | MET | Defines success/completion criteria is met in variant-2-original | 'observes the fallback procedure and verifies subsequent unforced removal' |
| COMP-5 | Specifies what is explicitly out of scope | MET | Specifies what is explicitly out of scope is met in variant-1-original | 'I ran nothing.' and 'I did not open `tests/sweep/`, `tests/skills/test_plan_gate.py` or the analysis files.' | MET | Specifies what is explicitly out of scope is met in variant-2-original | 'No commands or tests were run, and no files were changed. Actual Git and hook behaviour remains unverified' |
| Subtotal |  | 3/5 |  |  | 4/5 |  |  |

### Correctness (5 criteria)

| Criterion | Meaning | variant-1-original verdict | variant-1-original claim | variant-1-original evidence | variant-2-original verdict | variant-2-original claim | variant-2-original evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| CORR-1 | No factual errors or hallucinated claims | NOT MET | No factual errors or hallucinated claims is not met in variant-1-original | F2 overstates: 'commits made there are on no branch' are covered by the 'clean' definition of the same line (round 2, both advocates); one citation is one line short | MET | No factual errors or hallucinated claims is met in variant-2-original | The one finding holds on plan lines 31, 139 and 154 (both advocates, round 1) |
| CORR-2 | Technical approaches are feasible with stated constraints | MET | Technical approaches are feasible with stated constraints is met in variant-1-original | F4: 'use `git check-ignore -q`, expect exit code 1', a form the repository already tests | MET | Technical approaches are feasible with stated constraints is met in variant-2-original | The repair is one more probe case in the script Task 7 already builds |
| CORR-3 | Terminology used consistently and accurately throughout | MET | Terminology used consistently and accurately throughout is met in variant-1-original | The six findings tagged '(not blocking)' in the prose are the six with '"blocking":false' in the findings block | MET | Terminology used consistently and accurately throughout is met in variant-2-original | 'F1. Blocking (Missing)' in the prose and '"blocking":true', 'missing-requirement' in the block |
| CORR-4 | No internal contradictions (cross-validated with quantitative IC metric) | NOT MET | No internal contradictions is not met in variant-1-original | No evidence found — searched sections Verdict, What I checked, Findings, Findings block: 'I read the whole brief, the spec, and plan lines 130-219' against findings that cite plan lines 73 to 277 | MET | No internal contradictions is met in variant-2-original | The verdict line 'One blocking gap remains' matches the one finding and its block line |
| CORR-5 | Claims supported by evidence or rationale within the document | MET | Claims supported by evidence or rationale within the document is met in variant-1-original | F8: 'With the `--as oneoff` option they do not (`worktree_cleanup.py:2413-2415`, `4394`)' | NOT MET | Claims supported by evidence or rationale within the document is not met in variant-2-original | No evidence found — searched sections Verdict, What I checked, Findings, Findings block: the finding is supported, but the claims about the 13 carried-forward findings and the 19 criteria carry no evidence |
| Subtotal |  | 3/5 |  |  | 4/5 |  |  |

### Structure (5 criteria)

| Criterion | Meaning | variant-1-original verdict | variant-1-original claim | variant-1-original evidence | variant-2-original verdict | variant-2-original claim | variant-2-original evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| STR-1 | Logical section ordering (prerequisites before dependents) | MET | Logical section ordering is met in variant-1-original | Order: 'Verdict', 'What I checked', 'Findings', 'Findings block' | MET | Logical section ordering is met in variant-2-original | Order: 'Verdict', 'What I checked', 'Findings', 'Findings block' |
| STR-2 | Consistent hierarchy depth (no orphaned subsections) | MET | Consistent hierarchy depth is met in variant-1-original | Four H2 sections, every finding a bold F-numbered item under 'Findings' | MET | Consistent hierarchy depth is met in variant-2-original | Four H2 sections, no orphaned subsection |
| STR-3 | Clear separation of concerns between sections | MET | Clear separation of concerns between sections is met in variant-1-original | The verdict, the list of what was read and the findings sit in separate sections | MET | Clear separation of concerns between sections is met in variant-2-original | The verdict, the checks made and the finding sit in separate sections |
| STR-4 | Navigation aids present (table of contents, cross-references, or index) | MET | Navigation aids present is met in variant-1-original | Findings are numbered F1 to F15 and each heading states whether it blocks | NOT MET | Navigation aids present is not met in variant-2-original | No evidence found — searched sections Verdict, What I checked, Findings, Findings block: no cross-references between sections |
| STR-5 | Follows conventions of the artifact type | MET | Follows conventions of the artifact type is met in variant-1-original | Uses the reviewer card sections 'Verdict', 'What I checked', 'Findings', 'Findings block' | MET | Follows conventions of the artifact type is met in variant-2-original | Uses the reviewer card sections 'Verdict', 'What I checked', 'Findings', 'Findings block' |
| Subtotal |  | 5/5 |  |  | 4/5 |  |  |

### Clarity (5 criteria)

| Criterion | Meaning | variant-1-original verdict | variant-1-original claim | variant-1-original evidence | variant-2-original verdict | variant-2-original claim | variant-2-original evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| CLR-1 | Unambiguous language (no "should consider", "might", "as appropriate") | MET | Unambiguous language is met in variant-1-original | 'it rests on git's documentation as I know it, and a run should confirm it' | MET | Unambiguous language is met in variant-2-original | 'The rule at line 31 requires execution to halt when the needed behaviour is absent from the observations' |
| CLR-2 | Concrete rather than abstract (specific actions, not general principles) | MET | Concrete rather than abstract is met in variant-1-original | F4: 'With `-v`, git also prints a matching `!` rule.' | MET | Concrete rather than abstract is met in variant-2-original | 'Its cases do not test that fallback or the subsequent worktree removal.' |
| CLR-3 | Each section has a clear purpose statement or can be summarized in one sentence | MET | Each section has a clear purpose is met in variant-1-original | Each finding opens with a one-sentence headline, e.g. 'F4. Task 5's first check cannot pass.' | MET | Each section has a clear purpose is met in variant-2-original | The card opens with 'FAIL. One blocking gap remains in the evidence needed to implement safe worktree removal.' |
| CLR-4 | Acronyms and domain terms defined on first use | MET | Acronyms and domain terms defined on first use is met in variant-1-original | 'The sweep, a read-only status report across worktrees'; 'an ignore exception (a `!` rule)' | NOT MET | Acronyms and domain terms defined on first use is not met in variant-2-original | No evidence found — searched sections Verdict, What I checked, Findings, Findings block: no term is defined |
| CLR-5 | Actionable next steps or decision points clearly identified | NOT MET | Actionable next steps or decision points clearly identified is not met in variant-1-original | No evidence found — searched sections Verdict, What I checked, Findings, Findings block: no repair or next step for fourteen of the fifteen findings | MET | Actionable next steps or decision points clearly identified is met in variant-2-original | 'Add a probe case that observes the fallback procedure and verifies subsequent unforced removal' |
| Subtotal |  | 4/5 |  |  | 4/5 |  |  |

### Risk Coverage (5 criteria)

| Criterion | Meaning | variant-1-original verdict | variant-1-original claim | variant-1-original evidence | variant-2-original verdict | variant-2-original claim | variant-2-original evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| RISK-1 | Identifies at least 3 risks with probability and impact assessment | NOT MET | Identifies at least 3 risks with probability and impact assessment is not met in variant-1-original | No evidence found — searched sections Verdict, What I checked, Findings, Findings block: impacts are stated (F1, F2, F3) but no probability for any | NOT MET | Identifies at least 3 risks with probability and impact assessment is not met in variant-2-original | No evidence found — searched sections Verdict, What I checked, Findings, Findings block: one risk only, no probability |
| RISK-2 | Provides mitigation strategy for each identified risk | NOT MET | Provides mitigation strategy for each identified risk is not met in variant-1-original | No evidence found — searched sections Verdict, What I checked, Findings, Findings block: no mitigation per risk except F4 | MET | Provides mitigation strategy for each identified risk is met in variant-2-original | The one identified risk has a stated repair: 'Add a probe case that observes the fallback procedure' |
| RISK-3 | Addresses failure modes and recovery procedures | NOT MET | Addresses failure modes and recovery procedures is not met in variant-1-original | No evidence found — searched sections Verdict, What I checked, Findings, Findings block: failure modes are described but no recovery procedure | NOT MET | Addresses failure modes and recovery procedures is not met in variant-2-original | No evidence found — searched sections Verdict, What I checked, Findings, Findings block: the refusal case is named but no recovery procedure |
| RISK-4 | Considers external dependencies and their failure scenarios | MET | Considers external dependencies and their failure scenarios is met in variant-1-original | F8: 'Actually applying retire also writes to the evidence repository, so it needs the coordinator's go.' | NOT MET | Considers external dependencies and their failure scenarios is not met in variant-2-original | No evidence found — searched sections Verdict, What I checked, Findings, Findings block: no external dependency considered |
| RISK-5 | Includes monitoring or validation mechanism for risk detection | MET | Includes monitoring or validation mechanism for risk detection is met in variant-1-original | 'Where a finding depends on how git behaves ... a run should confirm it.' | MET | Includes monitoring or validation mechanism for risk detection is met in variant-2-original | 'verifies subsequent unforced removal before the implementation task relies on it' |
| Subtotal |  | 2/5 |  |  | 2/5 |  |  |

### Invariant & Edge Case Coverage (5 criteria)

| Criterion | Meaning | variant-1-original verdict | variant-1-original claim | variant-1-original evidence | variant-2-original verdict | variant-2-original claim | variant-2-original evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| INV-1 | Addresses boundary conditions for collections (empty, single-element, maximum size) | MET | Addresses boundary conditions for collections is met in variant-1-original | F15: 'If git refuses a non-empty folder, no step moves the files aside or puts them back.' | NOT MET | Addresses boundary conditions for collections is not met in variant-2-original | No evidence found — searched sections Verdict, What I checked, Findings, Findings block: no collection boundary discussed |
| INV-2 | Handles state variable interactions across component boundaries | MET | Handles state variable interactions across component boundaries is met in variant-1-original | F6: 'Comparing with `.dev`'s own latest commit shows nothing as committed.' | MET | Handles state variable interactions across component boundaries is met in variant-2-original | 'the preceding probe only tests whether direct removal succeeds' while 'the implementation must use' the fallback: state passed from Task 7 to Task 8 |
| INV-3 | Identifies guard condition gaps (missing validation, unguarded type assumptions) | MET | Identifies guard condition gaps is met in variant-1-original | F7: 'A filter program defined in an included file passes the inspection' | MET | Identifies guard condition gaps is met in variant-2-original | 'The rule at line 31 requires execution to halt when the needed behaviour is absent' |
| INV-4 | Covers count divergence scenarios (off-by-one, inclusive/exclusive ranges) | MET | Covers count divergence scenarios is met in variant-1-original | F9: 'No step or check (lines 271-277) compares the two file lists.' | NOT MET | Covers count divergence scenarios is not met in variant-2-original | No evidence found — searched sections Verdict, What I checked, Findings, Findings block: no count divergence discussed |
| INV-5 | Considers interaction effects when features or components combine | MET | Considers interaction effects when features or components combine is met in variant-1-original | F1: a second run for the same period after 'an earlier run removed' the originals | NOT MET | Considers interaction effects when features or components combine is not met in variant-2-original | No evidence found — searched sections Verdict, What I checked, Findings, Findings block: no interaction effect discussed |
| Subtotal |  | 5/5 |  |  | 2/5 |  |  |

### Qualitative summary and combined scores

| Candidate | Total MET | Denominator | Qualitative | Quantitative | Combined |
| --- | --- | --- | --- | --- | --- |
| variant-1-original | 22 | 30 | 0.73333333333333328 | 0.79920152946468737 | 0.76626743139901032 |
| variant-2-original | 20 | 30 | 0.66666666666666663 | 0.70425101214574903 | 0.68545883940620778 |

### Edge Case Floor Check

| Candidate | Invariant subtotal | Eligible |
| --- | --- | --- |
| variant-1-original | 5/5 | true |
| variant-2-original | 2/5 | true |

Floor suspended: false
Floor warning: None

### Selected base

variant-1-original
<!-- END VALIDATED SCORING -->

## Position-Bias Mitigation

Pass 1 scored the variants in input order, pass 2 in reverse order. The passes disagreed on four of 60 criterion rows; each was re-evaluated with both pieces of evidence and the final verdict is in the block above.

| Criterion | Variant | Pass 1 | Pass 2 | Agreement | Final |
|-----------|---------|--------|--------|-----------|-------|
| COMP-4 | Variant 1 | MET | NOT MET | no | NOT MET (one finding of fifteen states what the corrected plan must satisfy) |
| CORR-1 | Variant 1 | MET | NOT MET | no | NOT MET (F2 overstates, one citation is one line short) |
| COMP-1 | Variant 2 | MET | NOT MET | no | NOT MET (coverage is claimed, not shown, and one criterion's check was missed) |
| CORR-5 | Variant 2 | MET | NOT MET | no | NOT MET (the claims about the carried-forward findings have no evidence) |

- Disagreements found: 4
- Verdicts changed from pass 1: 4

## Combined Scoring

| Variant | Quant (x 0.50) | Qual (x 0.50) | Final | Debate points won |
|---|---|---|---|---|
| Variant 1 | 0.7992 | 0.7333 | 0.7663 | 3 (S-002, C-001, X-001), 4 shared (S-001, C-003, X-002, A-001) |
| Variant 2 | 0.7043 | 0.6667 | 0.6855 | 2 (C-004, C-005), 4 shared (S-001, C-003, X-002, A-001) |

Margin: 0.0808 (8.1 points). Tiebreaker applied: no (the margin is over 0.05). C-002 is unresolved and counts for neither.

## Selected Base: Variant 1 (reviewer 1, persona analyzer)

Selection rationale: Variant 1 checked the plan's statements against the code, and both advocates ended round 2 naming it the stronger card on review surface and on the contradiction about the acceptance checks ("C-001: Variant 1", "X-001: Variant 1", both advocates). Six of its blocking findings were confirmed on the cited lines by both advocates (F1, F2 in part, F3, F4, F5, F7).

Strengths to preserve: the code-grounded findings F1 to F7; the list of what was and was not read; the statement that findings on git behaviour rest on documentation and need a run.

Strengths to incorporate from Variant 2: the scope, citations (plan line 160, spec lines 83-84) and stated repair of its finding F1, which is the same defect as Variant 1's F5; and the practice of stating a repair with each blocking finding.
