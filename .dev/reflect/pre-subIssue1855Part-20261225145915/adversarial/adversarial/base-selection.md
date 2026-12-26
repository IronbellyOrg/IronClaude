# Base Selection Report

## Quantitative Scoring (50% weight)

Computed by `scoring/quant.py` (run twice, same output). Details only; the authoritative scores are in the validated block below.

| Metric | Weight | variant-1 detail | variant-2 detail |
|--------|--------|------------------|------------------|
| requirement_coverage | 0.30 | 9 of 9 topics | 6 of 9 topics (missing: decisions, case rules and early stop; seed, date, reader models and person; made-up sets per pass line) |
| internal_consistency | 0.25 | 0 contradictions in 10 findings | 0 contradictions in 3 findings |
| specificity_ratio | 0.15 | 69 concrete statements, 0 vague | 38 concrete statements, 0 vague |
| dependency_completeness | 0.15 | no internal finding references | 4 internal finding references, all resolved |
| section_coverage | 0.15 | 4 of 4 second-level sections | 4 of 4 second-level sections |

<!-- BEGIN VALIDATED SCORING -->
## Validated qualitative scoring

### Completeness (5 criteria)

| Criterion | Meaning | variant-1 verdict | variant-1 claim | variant-1 evidence | variant-2 verdict | variant-2 claim | variant-2 evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| COMP-1 | Covers all explicit requirements from source input | MET | Covers all explicit requirements from source input is met in variant-1 | variant-1-original.md:40: 'Files read: all of PLAN, SRC, SUB, REQ and DESIGN, plus REPORT1:67-83.' The findings cite each of the four sources the task names: SRC:1 (line 27), SUB:23 (line 12), REQ:117 and REQ:162-164 (lines 18-19), DESIGN:123-125 (line 13). | NOT MET | Covers all explicit requirements from source input is not met in variant-2 | variant-2-original.md:49 says it compared all seven acceptance checks and that 'The remaining acceptance areas have corresponding tasks', but it gives no line evidence for that clearance and has no finding on the reader case file, the layout acceptance check 4 names; its own advocate conceded the miss (debate/round1-advocate-2.md:25). A stated comparison without evidence does not show coverage, so pass 2 stands. |
| COMP-2 | Addresses edge cases and failure scenarios | MET | Addresses edge cases and failure scenarios is met in variant-1 | variant-1-original.md:21: 'The readers' trial therefore uses input that real cases never get.' and variant-1-original.md:34: 'REQ:292 gives the early-stop number twice, but PLAN:116 describes one replacement. The check at PLAN:121 would catch a miss.' | MET | Addresses edge cases and failure scenarios is met in variant-2 | variant-2-original.md:20: 'all tasks could pass without fixing the machine-readable result structure or requiring the readable result to open with ## In plain words and end with one word, PASS or FAIL.' |
| COMP-3 | Includes dependencies and prerequisites | MET | Includes dependencies and prerequisites is met in variant-1 | variant-1-original.md:30: 'Only Task 4 checks for that (PLAN:104), and it has no edit for that section. The general rule at PLAN:22 already binds Task 1' and variant-1-original.md:36: 'The progress ledger rejects an unknown last line' (the ledger rule the plan's hash location depends on). | MET | Includes dependencies and prerequisites is met in variant-2 | variant-2-original.md:49: 'I checked the answer quotations against their recorded source, the final-task dependency, the changed-copy hash-check sequence' and :11 'The two blocking defects need correction before execution.' |
| COMP-4 | Defines success/completion criteria | MET | Defines success/completion criteria is met in variant-1 | variant-1-original.md:15: 'Fix: copy part 4.6 too and name it in that check.' and variant-1-original.md:23: 'Fix: add T and the claimer's name to a block, and declare that as an addition.' Together with the verdict line 5 ('2 blocking') these say what must change for the plan to pass. | MET | Defines success/completion criteria is met in variant-2 | variant-2-original.md:54: 'NEXT \| Correct F1 and F2 before execution, and complete the coverage entries noted in F3.' and :11 'The two blocking defects need correction before execution.' |
| COMP-5 | Specifies what is explicitly out of scope | MET | Specifies what is explicitly out of scope is met in variant-1 | variant-1-original.md:46: 'Not done: I ran nothing and did not use the code index, since no code symbols are at issue.' | MET | Specifies what is explicitly out of scope is met in variant-2 | variant-2-original.md:56: 'No commands or tests were run. This is a pre-execution document review, not verification of an implemented experiment.' |
| Subtotal |  | 5/5 |  |  | 4/5 |  |  |

### Correctness (5 criteria)

| Criterion | Meaning | variant-1 verdict | variant-1 claim | variant-1 evidence | variant-2 verdict | variant-2 claim | variant-2 evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| CORR-1 | No factual errors or hallucinated claims | NOT MET | No factual errors or hallucinated claims is not met in variant-1 | variant-1-original.md:28: 'Neither the requirements nor the design has this rule.' This is false in part: merged-requirements.md:159 says 'Readers judge from the history up to the collection date' and design-spec.md:134 gives the collector a '--collection-date' argument. The card's own advocate conceded it (debate/round1-advocate-1.md:34 'is wrong in part'; debate/round2-advocate-1.md:7 'Conceded; I drop the item'). | NOT MET | No factual errors or hallucinated claims is not met in variant-2 | variant-2-original.md:31: 'That output passes Task 4's acceptance check while violating the source's single-statement requirement.' The plan defines 'stated once' as 'given as rules only in section 6' (plan line 22) and the repeated sentence sits in section 6; the card's own advocate withdrew the claim (debate/round2-advocate-2.md:3 and :11 'I cannot name a changed decision, required behaviour, acceptance outcome or quoted numerical value'). Also variant-2-original.md:49 'The remaining acceptance areas have corresponding tasks' was conceded as too broad (debate/round1-advocate-2.md:25), because the reader case layout of plan line 132 has no claim moment. |
| CORR-2 | Technical approaches are feasible with stated constraints | MET | Technical approaches are feasible with stated constraints is met in variant-1 | variant-1-original.md:15 and :23: the two proposed fixes are one copied design part (design-spec.md:123-125 is a single paragraph) named in the existing check, and one added field in a block declared as an addition; both fit the plan's copy rule and were accepted by both advocates (debate/round2-advocate-2.md:19-21). | NOT MET | Technical approaches are feasible with stated constraints is not met in variant-2 | variant-2-original.md:31: 'State each threshold in its pass line and use references elsewhere, apart from the explicitly permitted answer quotations and examples.' This fix conflicts with text the plan must copy word for word (merged-requirements.md:233 and :235 repeat the quarter; plan lines 94 and 102); conceded in debate/round2-advocate-2.md:7 'My proposed strict single-mention check would therefore need broader exceptions or changes to required copied content'. |
| CORR-3 | Terminology used consistently and accurately throughout | MET | Terminology used consistently and accurately throughout is met in variant-1 | variant-1-original.md:7: 'File short names (PLAN, SRC, SUB, REQ, DESIGN, REPORT1) are the ones in the brief.' The same short names and the same split 'Blocking' / 'Not blocking' are used in every item (lines 9-34), and the findings block carries the same split (blocking true for F1-F2, false for F3-F10, lines 51-60). | MET | Terminology used consistently and accurately throughout is met in variant-2 | variant-2-original.md:37 'F3. Medium, non-blocking' and :63 severity MAJOR with blocking false and a claim that starts 'Medium:'. In the findings block format a MAJOR finding that is not blocking is how a Medium finding is written, so the two lines say the same thing; the other grade words and task names match between headings and block (:16, :27, :61-62). Pass 2 stands. |
| CORR-4 | No internal contradictions (cross-validated with quantitative IC metric) | MET | No internal contradictions is met in variant-1 | variant-1-original.md:5: '2 blocking and 8 non-blocking findings' agrees with the body (items 1-2 under '## Blocking', items 3-10 under '## Not blocking') and with the findings block lines 51-60 (two rows blocking true, eight rows blocking false). No pair of opposing statements found in lines 5-46. | MET | No internal contradictions is met in variant-2 | variant-2-original.md:6: 'Two blocking plan defects and one non-blocking coverage weakness.' agrees with the three finding headings (lines 16, 27, 37) and with the blocking flags in the findings block (lines 61-63: true, true, false). No pair of opposing statements about the plan found in lines 6-56. |
| CORR-5 | Claims supported by evidence or rationale within the document | MET | Claims supported by evidence or rationale within the document is met in variant-1 | variant-1-original.md:12-14: each step of finding 1 carries a line reference ('SUB:23, also DESIGN:195', 'DESIGN:123-125', 'PLAN:131-135', 'PLAN:138'); the same pattern holds for items 2-10 (lines 18-34) and the citations arrays in lines 51-60. | MET | Claims supported by evidence or rationale within the document is met in variant-2 | variant-2-original.md:22-25, 33-35 and 43-45: each of the three findings ends with an 'Evidence:' list of full file paths with line numbers. |
| Subtotal |  | 4/5 |  |  | 3/5 |  |  |

### Structure (5 criteria)

| Criterion | Meaning | variant-1 verdict | variant-1 claim | variant-1 evidence | variant-2 verdict | variant-2 claim | variant-2 evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| STR-1 | Logical section ordering (prerequisites before dependents) | MET | Logical section ordering is met in variant-1 | variant-1-original.md:5-48: verdict line, then '## Blocking' (line 9), '## Not blocking' (line 25), '## What I checked' (line 38), '## Findings block' (line 48): the verdict comes first, the findings that decide it next, the supporting record last. | MET | Logical section ordering is met in variant-2 | variant-2-original.md:6-58: verdict line, '## In plain words' (line 8), '## Findings' with blocking findings before the non-blocking one (lines 14-45), '## What I checked' (line 47), '## Findings block' (line 58). |
| STR-2 | Consistent hierarchy depth (no orphaned subsections) | MET | Consistent hierarchy depth is met in variant-1 | variant-1-original.md:9, 25, 38, 48: four second-level headings and no deeper heading; findings are numbered 1 to 10 in one run across the two finding sections, so no sub-section is left without a parent. | MET | Consistent hierarchy depth is met in variant-2 | variant-2-original.md:14-37: the three findings are third-level headings (### F1, ### F2, ### F3) under the one second-level heading '## Findings'; no other section has sub-headings and none is orphaned. |
| STR-3 | Clear separation of concerns between sections | MET | Clear separation of concerns between sections is met in variant-1 | variant-1-original.md:9 '## Blocking' holds only the two blocking findings, :25 '## Not blocking' holds the eight others and the one item ruled not a defect (line 36), :38 '## What I checked' holds only the record of checks. | MET | Clear separation of concerns between sections is met in variant-2 | variant-2-original.md:8 '## In plain words' holds background, answers and risks only; :14 '## Findings' holds the three findings only; :47 '## What I checked' holds the record of checks and the status table. |
| STR-4 | Navigation aids present (table of contents, cross-references, or index) | MET | Navigation aids present is met in variant-1 | variant-1-original.md:7 names the short names used for every cross-reference; prose items 1-10 match block ids F1-F10 (lines 51-60); items cross-refer, for example line 31 '(also the earlier reader's)' and line 30 'The earlier reader's pass-number finding is right.' | MET | Navigation aids present is met in variant-2 | variant-2-original.md:39: 'the omitted layout requirement contains the concrete omission reported in F1' (a cross-reference by finding id); heading ids F1-F3 (lines 16, 27, 37) match the block ids (lines 61-63); evidence lists give full paths with lines. |
| STR-5 | Follows conventions of the artifact type | MET | Follows conventions of the artifact type is met in variant-1 | variant-1-original.md:1-3 header lines (persona, model_class, model), :5 a binary verdict 'Verdict: FAIL.', :38-46 a statement of what was checked, :50-61 a findings-v2 block, :63 reviewer_model_self_report line. | MET | Follows conventions of the artifact type is met in variant-2 | variant-2-original.md:1-4 header lines (persona, model_class, model, model_observed), :6 a binary verdict 'FAIL.', :8-12 '## In plain words' with Background, What each answer does and Risks, :47-49 a statement of what was checked, :60-64 a findings-v2 block, :66 reviewer_model_self_report line. |
| Subtotal |  | 5/5 |  |  | 5/5 |  |  |

### Clarity (5 criteria)

| Criterion | Meaning | variant-1 verdict | variant-1 claim | variant-1 evidence | variant-2 verdict | variant-2 claim | variant-2 evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| CLR-1 | Unambiguous language (no "should consider", "might", "as appropriate") | MET | Unambiguous language is met in variant-1 | variant-1-original.md:14: 'Task 6 copies parts 4.1 to 4.5 and 5.2 only (PLAN:131-135). Its check at PLAN:138 would pass without 4.6.' Findings are stated as facts; none of the phrases 'should consider', 'might' or 'as appropriate' occurs in lines 5-46. | MET | Unambiguous language is met in variant-2 | variant-2-original.md:18: 'Task 6 copies design sections 4.1-4.5 and 5.2 but omits section 4.6. Its acceptance criteria likewise omit that section.' None of the phrases 'should consider', 'might' or 'as appropriate' occurs in lines 6-56. |
| CLR-2 | Concrete rather than abstract (specific actions, not general principles) | MET | Concrete rather than abstract is met in variant-1 | variant-1-original.md:32: 'The Task 7 title says ten made-up case sets (PLAN:145), but PLAN:162-166 lists fifteen.' and :15 'Fix: copy part 4.6 too and name it in that check.' | MET | Concrete rather than abstract is met in variant-2 | variant-2-original.md:29: 'Within section 6, its instructions require the quarter threshold in the pass line and repeat it in the operative sentence Decide's answer: one quarter stands.' |
| CLR-3 | Each section has a clear purpose statement or can be summarized in one sentence | MET | Each section has a clear purpose statement or can be summarized in one sentence is met in variant-1 | variant-1-original.md:9, 25, 38, 48: the four headings ('Blocking', 'Not blocking', 'What I checked', 'Findings block') each name their one purpose, and every finding opens with a bold one-sentence summary (for example line 11 'The result file layout is missing'). | MET | Each section has a clear purpose statement or can be summarized in one sentence is met in variant-2 | variant-2-original.md:10: 'Background: This review checks whether the proposed tasks would produce the analysis plan required by the source.' Each finding heading states its point in one line (lines 16, 27, 37). |
| CLR-4 | Acronyms and domain terms defined on first use | NOT MET | Acronyms and domain terms defined on first use is not met in variant-1 | variant-1-original.md:7: 'File short names (PLAN, SRC, SUB, REQ, DESIGN, REPORT1) are the ones in the brief.' The six short names are never expanded inside the card, so a reader without the brief cannot resolve them; conceded by the card's advocate (debate/round1-advocate-1.md:38 'it uses short names defined only in its brief'). | MET | Acronyms and domain terms defined on first use is met in variant-2 | variant-2-original.md:23-25: files are named by full path, not by a short name that needs the brief, and :10-12 explains the review in plain words before any detail. No undefined acronym found in lines 6-56. |
| CLR-5 | Actionable next steps or decision points clearly identified | MET | Actionable next steps or decision points clearly identified is met in variant-1 | variant-1-original.md:15 and :23 give a 'Fix:' line for each blocking finding, and :36 names a decision point for the approver: 'The approver should know that progress.md will hold only a pointer to the hash, not the hash itself.' | MET | Actionable next steps or decision points clearly identified is met in variant-2 | variant-2-original.md:54: 'NEXT \| Correct F1 and F2 before execution, and complete the coverage entries noted in F3.' and :11 'What each answer does: No answer needed.' |
| Subtotal |  | 4/5 |  |  | 5/5 |  |  |

### Risk Coverage (5 criteria)

| Criterion | Meaning | variant-1 verdict | variant-1 claim | variant-1 evidence | variant-2 verdict | variant-2 claim | variant-2 evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| RISK-1 | Identifies at least 3 risks with probability and impact assessment | NOT MET | Identifies at least 3 risks with probability and impact assessment is not met in variant-1 | No evidence found of a probability assessment, searched sections Blocking, Not blocking, What I checked and the findings block. Ten risks are listed with an impact grade (blocking or not, MAJOR or MINOR), but none states how likely it is. | NOT MET | Identifies at least 3 risks with probability and impact assessment is not met in variant-2 | No evidence found of a probability assessment, searched sections In plain words, Findings, What I checked and the findings block. Three risks are listed with an impact grade (two blocking, one medium), but none states how likely it is. |
| RISK-2 | Provides mitigation strategy for each identified risk | NOT MET | Provides mitigation strategy for each identified risk is not met in variant-1 | No evidence found for items 3 to 10, searched section Not blocking (lines 27-34): only items 1 and 2 carry a 'Fix:' line (lines 15 and 23). Item 3 ends 'No listed edit fixes the sentence' and item 5 ends 'The check at PLAN:138 does not allow the correction', with no fix proposed. | MET | Provides mitigation strategy for each identified risk is met in variant-2 | variant-2-original.md:31: 'State each threshold in its pass line and use references elsewhere' (F2); :41 'Add coverage entries for these source spans.' (F3); :54 'Correct F1 and F2 before execution, and complete the coverage entries noted in F3.' (covers F1, whose correction is to add the omitted section 4.6 named at :18). |
| RISK-3 | Addresses failure modes and recovery procedures | MET | Addresses failure modes and recovery procedures is met in variant-1 | variant-1-original.md:31: failure mode 'A stale line gets frozen ... stays in the fingerprinted file, because the last task changes only the answer line (PLAN:184)'; :21-23: failure mode 'The readers' trial therefore uses input that real cases never get' with the recovery 'Fix: add T and the claimer's name to a block, and declare that as an addition.' | MET | Addresses failure modes and recovery procedures is met in variant-2 | variant-2-original.md:20: failure mode 'all tasks could pass without fixing the machine-readable result structure'; :12 'The current checks can accept missing result-file layouts and repeated pass thresholds.'; recovery at :54 'Correct F1 and F2 before execution'. |
| RISK-4 | Considers external dependencies and their failure scenarios | MET | Considers external dependencies and their failure scenarios is met in variant-1 | variant-1-original.md:36: 'The progress ledger rejects an unknown last line (/home/coder/.claude/skills/sc-implement-protocol/refs/ledger.md:127).' and :45 'Reader models: both gateway names appear in src/superclaude/agents/.' | NOT MET | Considers external dependencies and their failure scenarios is not met in variant-2 | No evidence found, searched sections In plain words, Findings, What I checked and the findings block: the card names no dependency outside the plan and its four source files (no ledger rule, tool, model or service) and no way such a dependency could fail. |
| RISK-5 | Includes monitoring or validation mechanism for risk detection | MET | Includes monitoring or validation mechanism for risk detection is met in variant-1 | variant-1-original.md:15: 'Fix: copy part 4.6 too and name it in that check.' (extends the acceptance check so the gap is detected) and :34 'The check at PLAN:121 would catch a miss.' | MET | Includes monitoring or validation mechanism for risk detection is met in variant-2 | variant-2-original.md:29: 'Task 4 instead checks only for repetitions outside sections 6, 9 and 10.' and :18 'Its acceptance criteria likewise omit that section.' Both findings examine whether the plan's acceptance checks detect the defect, and :12 states the result: 'The current checks can accept missing result-file layouts and repeated pass thresholds.' |
| Subtotal |  | 3/5 |  |  | 3/5 |  |  |

### Invariant & Edge Case Coverage (5 criteria)

| Criterion | Meaning | variant-1 verdict | variant-1 claim | variant-1 evidence | variant-2 verdict | variant-2 claim | variant-2 evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| INV-1 | Addresses boundary conditions for collections (empty, single-element, maximum size) | NOT MET | Addresses boundary conditions for collections is not met in variant-1 | No evidence found, searched sections Blocking, Not blocking, What I checked and the findings block: no statement about an empty, single-element or maximum-size list or set. | NOT MET | Addresses boundary conditions for collections is not met in variant-2 | No evidence found, searched sections In plain words, Findings, What I checked and the findings block: no statement about an empty, single-element or maximum-size list or set. |
| INV-2 | Handles state variable interactions across component boundaries | MET | Handles state variable interactions across component boundaries is met in variant-1 | variant-1-original.md:31: 'Point 4 is open (PLAN:35) stays in the fingerprinted file, because the last task changes only the answer line (PLAN:184)' (a status written by Task 1 and left stale by Task 8) and :29 'In the plan file those parts are 8.1 and 8.2' (references that break when text moves from the design file into the plan file). | NOT MET | Handles state variable interactions across component boundaries is not met in variant-2 | No evidence found, searched sections Findings and What I checked: F1 and F2 each stay inside one task (Task 6, Task 4) and F3 concerns the review's coverage table. Line 49 lists 'the final-task dependency' as checked but reports nothing about a value written by one task and changed or left stale by another. |
| INV-3 | Identifies guard condition gaps (missing validation, unguarded type assumptions) | MET | Identifies guard condition gaps is met in variant-1 | variant-1-original.md:14: 'Its check at PLAN:138 would pass without 4.6.' and :29 'The check at PLAN:138 does not allow the correction.' | MET | Identifies guard condition gaps is met in variant-2 | variant-2-original.md:29: 'Task 4 instead checks only for repetitions outside sections 6, 9 and 10.' and :18 'Its acceptance criteria likewise omit that section.' |
| INV-4 | Covers count divergence scenarios (off-by-one, inclusive/exclusive ranges) | MET | Covers count divergence scenarios is met in variant-1 | variant-1-original.md:32: 'The Task 7 title says ten made-up case sets (PLAN:145), but PLAN:162-166 lists fifteen.' and :34 'REQ:292 gives the early-stop number twice, but PLAN:116 describes one replacement.' | MET | Covers count divergence scenarios is met in variant-2 | variant-2-original.md:29: 'The sub-issue requires the pass numbers to be stated once ... its instructions require the quarter threshold in the pass line and repeat it' (one statement required, two produced). |
| INV-5 | Considers interaction effects when features or components combine | MET | Considers interaction effects when features or components combine is met in variant-1 | variant-1-original.md:20-21: 'The eight blocks fixed at PLAN:132 include neither T nor the rule for working it out. The made-up practice histories do give T (PLAN:151).' (the practice set and the real case layout combine into a trial that does not test the real input) and :30 (Task 1's copied text against Task 4's search). | MET | Considers interaction effects when features or components combine is met in variant-2 | variant-2-original.md:29-31: the pass-line edit and the 'Decide's answer' sentence edit combine with the search's excluded sections: 'That output passes Task 4's acceptance check'; :39 links the coverage-table gap to F1: 'the omitted layout requirement contains the concrete omission reported in F1'. |
| Subtotal |  | 4/5 |  |  | 3/5 |  |  |

### Qualitative summary and combined scores

| Candidate | Total MET | Denominator | Qualitative | Quantitative | Combined |
| --- | --- | --- | --- | --- | --- |
| variant-1 | 25 | 30 | 0.83333333333333337 | 1 | 0.91666666666666674 |
| variant-2 | 23 | 30 | 0.76666666666666672 | 0.90000000000000002 | 0.83333333333333337 |

### Edge Case Floor Check

| Candidate | Invariant subtotal | Eligible |
| --- | --- | --- |
| variant-1 | 4/5 | true |
| variant-2 | 3/5 | true |

Floor suspended: false
Floor warning: None

### Selected base

variant-1
<!-- END VALIDATED SCORING -->

**Scoring record validation**: `validate_scoring.py scoring-record.json --candidates candidate-inputs.json --report base-selection.md`, exit 0, output saved as `validated-scoring.json`.

## Position-Bias Mitigation

Pass 1 read the variants in input order, pass 2 in reverse order (`scoring/pass-1.json`, `scoring/pass-2.json`).

| Criterion | Variant | Pass 1 | Pass 2 | Agreement | Final |
|-----------|---------|--------|--------|-----------|-------|
| COMP-1 | variant-2 | MET | NOT MET | DISAGREE | NOT MET (a stated comparison without evidence does not show coverage) |
| CORR-3 | variant-2 | NOT MET | MET | DISAGREE | MET (a MAJOR finding that is not blocking is how a Medium finding is written in the findings block) |

Disagreements re-evaluated: 2
Final verdicts changed against pass 1: 2

## Margin and tiebreaker

The selected base leads by more than the 5% threshold, so no tiebreaker was applied.
**Tiebreaker applied**: No

## Selection Rationale

The base is the card of the first reviewer. It covers every acceptance check of the sub-issue with line evidence, it alone found the reader case file gap, and it lost only one debated point on substance (the cutoff item, which its own advocate dropped).

### Strengths to Preserve from Base
1. Line evidence for each of the seven acceptance checks.
2. The reader case file finding and its fix line.
3. The record of what was not checked.

### Strengths to Incorporate from Non-Base Variants
1. From the second card: the plain-words opening with Background, What each answer does and Risks.
2. From the second card: the consequence statement of the shared blocking finding (its line 20).
3. From the second card: full file paths in place of short names, and the medium finding on the review's coverage table.
4. From the probe and its follow-up round: the wider scope of the reader case file finding, the detail of the result layout fix, and the third blocking finding.
