# Base Selection Report

Candidates (original invocation order, saved before evaluation in `candidate-inputs.json`): `variant-1-original` (reviewer-1 card, sonnet class), `variant-2-original` (reviewer-2 card, haiku class). Scoring record: `scoring-record.json`. Validator: `~/.claude/skills/sc-adversarial-protocol/scripts/validate_scoring.py` (render exit 0, then final `--report` gate; output saved as `validated-scoring.json`).

Source requirements for the quantitative layer: the two cards carry no formal requirement IDs, so the requirement set is the 12 defects that survived the debate (MR-1 to MR-12 of `merged-review.md`). A variant covers a requirement when one of its findings is the same defect.

## Quantitative Scoring (50% weight)

| Metric | Weight | Variant 1 (sonnet:analyzer) | Variant 2 (haiku:qa) |
|--------|--------|-----------------------------|----------------------|
| requirement_coverage (RC) | 0.30 | 0.5833 (7 of 12: MR-1, MR-2, MR-3, MR-6, MR-8, MR-10, MR-11) | 0.3333 (4 of 12: MR-1, MR-4, MR-5, MR-9) |
| internal_consistency (IC) | 0.25 | 0.8750 (1 contradiction in 8 claims: F5 graded Medium although the same class as F1 and F2, which are Blocking) | 1.0000 (0 in 4 claims) |
| specificity_ratio (SR) | 0.15 | 0.9091 (10 concrete of 11 substantive statements; the vague one is the summary clause "hold as the brief says") | 0.8571 (6 of 7; the vague one is "Most requested behavior has a corresponding task") |
| dependency_completeness (DC) | 0.15 | 0.9167 (11 of 12 internal references resolve; "Brief candidates C-2 to C-5" does not) | 0.8000 (4 of 5; "artifacts/coverage-matrix.json" is given without its folder) |
| section_coverage (SC) | 0.15 | 1.0000 (1 H2 section of max 1) | 1.0000 (1 of max 1) |
| **quant_score** | | **0.8176** | **0.7486** |

The quant scores are the values stored in the scoring record; the validator re-derives the combination.

<!-- BEGIN VALIDATED SCORING -->
## Validated qualitative scoring

### Completeness (5 criteria)

| Criterion | Meaning | variant-1-original verdict | variant-1-original claim | variant-1-original evidence | variant-2-original verdict | variant-2-original claim | variant-2-original evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| COMP-1 | Covers all explicit requirements from source input | NOT MET | Covers all explicit requirements from source input is not met in variant-1-original | No evidence found - searched summary (variant-1-original.md:8-13), findings_prose F1-F8 (:15-22) and the findings-v2 block (:26-33): 7 of the 12 defects the debate validated are covered; the Task 5/6 ordering, the installer clause, the refusal-token loop and the role-argument text are absent. | NOT MET | Covers all explicit requirements from source input is not met in variant-2-original | No evidence found - searched summary (variant-2-original.md:8-11), deviations (:12-32) and findings block (:36-39): 4 of the 12 validated defects are covered; Task 2, Task 3, NOT_OUTPUT, the refusal-token loop and others are absent. |
| COMP-2 | Addresses edge cases and failure scenarios | MET | Addresses edge cases and failure scenarios is met in variant-1-original | variant-1-original.md:15 F1 'timeout hidden still reaches its first gh call; a sleeping fake gh is counted as a failed read' and :16 F2 'Fall-through after step 2 is undefined' name edge and failure scenarios. | MET | Addresses edge cases and failure scenarios is met in variant-2-original | variant-2-original.md:26 n:3 'conditionally instructs the executor to edit the installer' and :21 n:2 deferred prerequisites are edge-path findings. |
| COMP-3 | Includes dependencies and prerequisites | MET | Includes dependencies and prerequisites is met in variant-1-original | variant-1-original.md:15 F1 sets Task 2 against the later Tasks 3 and 4, and :22 F8 names the command test that stays red until Task 8: prerequisites are identified. | MET | Includes dependencies and prerequisites is met in variant-2-original | variant-2-original.md:21 n:2 'the ordered acceptance checks require work from later tasks': prerequisites between Tasks 5, 6 and 7 are identified. |
| COMP-4 | Defines success/completion criteria | NOT MET | Defines success/completion criteria is not met in variant-1-original | No evidence found - searched summary (:8-13), prose and findings block: counts of blocking and Medium findings are given but there is no pass/fail verdict or completion criterion for the review. | MET | Defines success/completion criteria is met in variant-2-original | variant-2-original.md:11 'Outcome FAIL: three blocking findings and one non-blocking finding.' |
| COMP-5 | Specifies what is explicitly out of scope | NOT MET | Specifies what is explicitly out of scope is not met in variant-1-original | No evidence found - searched summary and prose for an out-of-scope statement; none. | NOT MET | Specifies what is explicitly out of scope is not met in variant-2-original | No evidence found - searched summary and deviations; ':11 No commands or tests were run' is a limitation, not an out-of-scope statement. |
| Subtotal |  | 2/5 |  |  | 3/5 |  |  |

### Correctness (5 criteria)

| Criterion | Meaning | variant-1-original verdict | variant-1-original claim | variant-1-original evidence | variant-2-original verdict | variant-2-original claim | variant-2-original evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| CORR-1 | No factual errors or hallucinated claims | NOT MET | No factual errors or hallucinated claims is not met in variant-1-original | variant-1-original.md:20 F6 says spec test 3 is in no task test list, but plan line 111 adds 'the default-value test of design test 3' (checked by both advocates, plan 82 and 111); :22 F8 reports a defect that no acceptance check names; :16 F2 'never dispatches' is overstated. | MET | No factual errors or hallucinated claims is met in variant-2-original | The model-id mismatch sits in harness metadata (variant-2-original.md:3-4, :42), not in a review claim; the review claims F1-F3 (:16, :21, :26) were verified by both advocates and F4's matrix facts are true in substance, so CORR-1 stays MET. |
| CORR-2 | Technical approaches are feasible with stated constraints | MET | Technical approaches are feasible with stated constraints is met in variant-1-original | variant-1-original.md:15 'move those two tests to Task 3 or 4, or let the interim body make a gh read' and :16 'a log that is not proof means skip to the next run' are workable fixes. | NOT MET | Technical approaches are feasible with stated constraints is not met in variant-2-original | No evidence found - searched deviations (:12-32) and findings block (:36-39): no fix or approach is proposed in any of the four entries. |
| CORR-3 | Terminology used consistently and accurately throughout | MET | Terminology used consistently and accurately throughout is met in variant-1-original | Prose grades use one form on :15-22 ('Blocking (Decision)', 'Blocking (Missing)', 'Medium', 'Note') and the findings-v2 flags on :26-33 map to them. | NOT MET | Terminology used consistently and accurately throughout is not met in variant-2-original | variant-2-original.md:14, :19, :24, :29 label all four entries Drift, including an ordering defect (n:2) and a review-artifact complaint (n:4): the deviation category is not used accurately. |
| CORR-4 | No internal contradictions (cross-validated with quantitative IC metric) | NOT MET | No internal contradictions (cross-validated with quantitative IC metric) is not met in variant-1-original | variant-1-original.md:19 F5 is category unpassable-check graded Medium (blocking false, :30) while F1 and F2 of the same class are graded Blocking (:26, :27): the grading rule is applied unevenly. | MET | No internal contradictions (cross-validated with quantitative IC metric) is met in variant-2-original | The four entries (variant-2-original.md:16, :21, :26, :31) do not contradict each other; Blocking x3 and Medium x1 match their stated reasons. |
| CORR-5 | Claims supported by evidence or rationale within the document | MET | Claims supported by evidence or rationale within the document is met in variant-1-original | Every finding carries plan, spec or repository line citations, with quotes, in the findings-v2 block (variant-1-original.md:26-33). | MET | Claims supported by evidence or rationale within the document is met in variant-2-original | Each finding cites plan and spec line spans (variant-2-original.md:36-39). |
| Subtotal |  | 3/5 |  |  | 3/5 |  |  |

### Structure (5 criteria)

| Criterion | Meaning | variant-1-original verdict | variant-1-original claim | variant-1-original evidence | variant-2-original verdict | variant-2-original claim | variant-2-original evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| STR-1 | Logical section ordering (prerequisites before dependents) | MET | Logical section ordering (prerequisites before dependents) is met in variant-1-original | variant-1-original.md: summary (:7-13), prose (:14-22), then the findings block (:23-34). | MET | Logical section ordering (prerequisites before dependents) is met in variant-2-original | variant-2-original.md: summary (:7-11), deviations (:12-32), findings block (:33-40). |
| STR-2 | Consistent hierarchy depth (no orphaned subsections) | MET | Consistent hierarchy depth (no orphaned subsections) is met in variant-1-original | Flat YAML keys plus one H2 ('## Findings block', variant-1-original.md:23); no orphaned level. | MET | Consistent hierarchy depth (no orphaned subsections) is met in variant-2-original | Flat YAML plus one H2 (variant-2-original.md:33). |
| STR-3 | Clear separation of concerns between sections | MET | Clear separation of concerns between sections is met in variant-1-original | Prose (:14), machine block (:25) and self-report (:36) are separate sections. | MET | Clear separation of concerns between sections is met in variant-2-original | Deviations (variant-2-original.md:12-32) are separate from the findings-v2 block (:35-40). |
| STR-4 | Navigation aids present (table of contents, cross-references, or index) | MET | Navigation aids present (table of contents, cross-references, or index) is met in variant-1-original | Ids F1-F8 tie each prose line (:15-22) to its findings-v2 line (:26-33). | MET | Navigation aids present (table of contents, cross-references, or index) is met in variant-2-original | Deviation n:1-4 map to F1-F4 in the same order. |
| STR-5 | Follows conventions of the artifact type | MET | Follows conventions of the artifact type is met in variant-1-original | Header comments, summary, findings_prose and a fenced findings-v2 block follow the reviewer card form shared with variant 2. | MET | Follows conventions of the artifact type is met in variant-2-original | Header comments, summary, deviations and a fenced findings-v2 block follow the reviewer card form. |
| Subtotal |  | 5/5 |  |  | 5/5 |  |  |

### Clarity (5 criteria)

| Criterion | Meaning | variant-1-original verdict | variant-1-original claim | variant-1-original evidence | variant-2-original verdict | variant-2-original claim | variant-2-original evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| CLR-1 | Unambiguous language (no "should consider", "might", "as appropriate") | MET | Unambiguous language (no "should consider", "might", "as appropriate") is met in variant-1-original | variant-1-original.md:15-22 state grade, claim and fix in plain words; no 'might' or 'as appropriate'. | NOT MET | Unambiguous language (no "should consider", "might", "as appropriate") is not met in variant-2-original | variant-2-original.md:21 says 'the whole-script test task' and 'the next task' instead of task numbers, so which tasks are meant must be inferred. |
| CLR-2 | Concrete rather than abstract (specific actions, not general principles) | MET | Concrete rather than abstract (specific actions, not general principles) is met in variant-1-original | variant-1-original.md:15-22 name plan lines 51, 53, 66, 68, test lines :81 and :1012 and quote the text. | NOT MET | Concrete rather than abstract (specific actions, not general principles) is not met in variant-2-original | No evidence found - searched deviations: n:2 and n:4 (:21, :31) stay at 'selected documentation tests' and 'requirement-bearing spans' without naming the check or the row. |
| CLR-3 | Each section has a clear purpose statement or can be summarized in one sentence | MET | Each section has a clear purpose statement or can be summarized in one sentence is met in variant-1-original | Each prose entry on variant-1-original.md:15-22 opens with its grade and a one-sentence claim. | MET | Each section has a clear purpose statement or can be summarized in one sentence is met in variant-2-original | variant-2-original.md:16, :21, :26, :31 each open with a grade and a one-sentence claim. |
| CLR-4 | Acronyms and domain terms defined on first use | NOT MET | Acronyms and domain terms defined on first use is not met in variant-1-original | No evidence found - searched prose (:15-22) and summary: NOT_OUTPUT, cmd_run, 'version proof', 'line-word test' and D-07 are used without definition. | MET | Acronyms and domain terms defined on first use is met in variant-2-original | variant-2-original.md:16 uses plain descriptions ('final full test suite, lint check') in place of project terms. |
| CLR-5 | Actionable next steps or decision points clearly identified | MET | Actionable next steps or decision points clearly identified is met in variant-1-original | variant-1-original.md:15 'Fix: move those two tests ...', :16 'Fix: ...', :17 'The row has to become run step (e), then Wave 2' give next steps. | NOT MET | Actionable next steps or decision points clearly identified is not met in variant-2-original | No evidence found - searched all four entries (:16, :21, :26, :31): none says what to change. |
| Subtotal |  | 4/5 |  |  | 2/5 |  |  |

### Risk Coverage (5 criteria)

| Criterion | Meaning | variant-1-original verdict | variant-1-original claim | variant-1-original evidence | variant-2-original verdict | variant-2-original claim | variant-2-original evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| RISK-1 | Identifies at least 3 risks with probability and impact assessment | NOT MET | Identifies at least 3 risks with probability and impact assessment is not met in variant-1-original | Criterion needs probability and impact; variant-1-original.md:14-22 give impact (grade, consequence) but no likelihood for any finding, so NOT MET. | NOT MET | Identifies at least 3 risks with probability and impact assessment is not met in variant-2-original | Criterion needs probability and impact; variant-2-original.md:16-31 give a grade and a consequence only, so NOT MET (same standard as variant 1). |
| RISK-2 | Provides mitigation strategy for each identified risk | NOT MET | Provides mitigation strategy for each identified risk is not met in variant-1-original | No evidence found - searched F1-F8 (:15-22): only F1, F2 and F3 carry a fix; F4-F8 name none. | NOT MET | Provides mitigation strategy for each identified risk is not met in variant-2-original | No evidence found - no mitigation in any of the four entries. |
| RISK-3 | Addresses failure modes and recovery procedures | MET | Addresses failure modes and recovery procedures is met in variant-1-original | variant-1-original.md:15-17 state failure modes (acceptance cannot pass, scan fall-through undefined, build never starts) and a fix route for each. | NOT MET | Addresses failure modes and recovery procedures is not met in variant-2-original | No evidence found - no failure-mode or recovery procedure in deviations (:12-32). |
| RISK-4 | Considers external dependencies and their failure scenarios | MET | Considers external dependencies and their failure scenarios is met in variant-1-original | variant-1-original.md:19 F5 depends on the existing line-word test and :21 F7 on docs/developer-guide/release-pipeline.md: external dependencies and their failure. | MET | Considers external dependencies and their failure scenarios is met in variant-2-original | variant-2-original.md:26 n:3 names the installer as a dependency outside the allowed file set. |
| RISK-5 | Includes monitoring or validation mechanism for risk detection | MET | Includes monitoring or validation mechanism for risk detection is met in variant-1-original | variant-1-original.md:19 F5 names the existing test (test_release_testing_protocol.py:1012) that detects the failure. | NOT MET | Includes monitoring or validation mechanism for risk detection is not met in variant-2-original | No evidence found - ':11 No commands or tests were run' and no detection mechanism is named. |
| Subtotal |  | 3/5 |  |  | 1/5 |  |  |

### Invariant & Edge Case Coverage (5 criteria)

| Criterion | Meaning | variant-1-original verdict | variant-1-original claim | variant-1-original evidence | variant-2-original verdict | variant-2-original claim | variant-2-original evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| INV-1 | Addresses boundary conditions for collections (empty, single-element, maximum size) | NOT MET | Addresses boundary conditions for collections (empty, single-element, maximum size) is not met in variant-1-original | Criterion asks for empty, single-element or maximum-size cases; F2 (variant-1-original.md:16) is about a non-empty scan with an undefined fall-through, not a collection boundary, so NOT MET. | NOT MET | Addresses boundary conditions for collections (empty, single-element, maximum size) is not met in variant-2-original | No evidence found - no collection boundary (empty, single, maximum) analysed in :12-32. |
| INV-2 | Handles state variable interactions across component boundaries | MET | Handles state variable interactions across component boundaries is met in variant-1-original | variant-1-original.md:19 F5: NOT_OUTPUT is shared state read by the line-word test across skill text and script. | MET | Handles state variable interactions across component boundaries is met in variant-2-original | variant-2-original.md:21 n:2: acceptance checks of Tasks 5 and 6 depend on state (tests, documents) produced by later tasks, across task boundaries. |
| INV-3 | Identifies guard condition gaps (missing validation, unguarded type assumptions) | MET | Identifies guard condition gaps (missing validation, unguarded type assumptions) is met in variant-1-original | variant-1-original.md:16 F2 undefined fall-through and :15 F1 interim body with no gh call are missing-guard findings. | MET | Identifies guard condition gaps (missing validation, unguarded type assumptions) is met in variant-2-original | variant-2-original.md:26 n:3 is a guard on a conditional edit against the allowed-set boundary (source.md:200-202). |
| INV-4 | Covers count divergence scenarios (off-by-one, inclusive/exclusive ranges) | MET | Covers count divergence scenarios (off-by-one, inclusive/exclusive ranges) is met in variant-1-original | variant-1-original.md:21 F7: 'Three scripts ... All three take the role values' becomes false with a fourth script (count divergence). | NOT MET | Covers count divergence scenarios (off-by-one, inclusive/exclusive ranges) is not met in variant-2-original | No evidence found - no count or range divergence raised. |
| INV-5 | Considers interaction effects when features or components combine | MET | Considers interaction effects when features or components combine is met in variant-1-original | variant-1-original.md:19 F5 (new parameter names x existing test) and :22 F8 (Will/Will Not bullets x parity test) are interaction effects. | MET | Considers interaction effects when features or components combine is met in variant-2-original | variant-2-original.md:21 n:2: the ban on manual workflow commands (Task 6) interacts with the removal of those commands (Task 7). |
| Subtotal |  | 4/5 |  |  | 3/5 |  |  |

### Qualitative summary and combined scores

| Candidate | Total MET | Denominator | Qualitative | Quantitative | Combined |
| --- | --- | --- | --- | --- | --- |
| variant-1-original | 21 | 30 | 0.69999999999999996 | 0.81761363636363638 | 0.75880681818181817 |
| variant-2-original | 17 | 30 | 0.56666666666666665 | 0.74857142857142855 | 0.65761904761904755 |

### Edge Case Floor Check

| Candidate | Invariant subtotal | Eligible |
| --- | --- | --- |
| variant-1-original | 4/5 | true |
| variant-2-original | 3/5 | true |

Floor suspended: false
Floor warning: None

### Selected base

variant-1-original
<!-- END VALIDATED SCORING -->

## Position-Bias Mitigation

Pass 1 evaluated Variant 1 then Variant 2; pass 2 evaluated Variant 2 then Variant 1, each criterion re-read cold. Both passes carry all 30 stable IDs for both variants (INV-1 to INV-5 included).

| Criterion | Variant | Pass 1 | Pass 2 | Agreement | Final |
|-----------|---------|--------|--------|-----------|-------|
| RISK-1 | Variant 1 | MET | NOT MET | DISAGREE | NOT MET (no likelihood given for any finding) |
| INV-1 | Variant 1 | MET | NOT MET | DISAGREE | NOT MET (F2 is a fall-through, not a collection boundary) |
| RISK-1 | Variant 2 | MET | NOT MET | DISAGREE | NOT MET (same standard as Variant 1) |
| CORR-1 | Variant 2 | MET | NOT MET | DISAGREE | MET (model-id mismatch is harness metadata, not a review claim) |

Disagreements re-evaluated: 4 of 60 criterion-variant pairs (2 of 30 for Variant 1, 2 of 30 for Variant 2; the other 56 pairs agreed in both passes).
Final verdicts that differ from pass 1: 3 (Variant 1 RISK-1, Variant 1 INV-1, Variant 2 RISK-1). Final verdicts that differ from pass 2: 1 (Variant 2 CORR-1).
The disagreements came from applying the criterion text strictly in pass 2 (probability, collection boundary) and the same standard was applied to both variants. This mitigates position bias; it does not establish factual correctness.

## Edge Case Floor and Combined Scoring (analysis outside the validated block)

- Both variants have at least 1 of 5 on Invariant & Edge Case Coverage, so both are eligible; the floor is not suspended (see the block above).
- Margin between the two combined scores: about 10.1 percentage points, above the 5 percent tiebreaker threshold, so the tiebreaker was not applied. For the record, the debate-performance level would not have changed the result: of the surviving findings, those only Variant 1 raised (MR-2, MR-3, MR-6, MR-8, MR-10, MR-11) outnumber those only Variant 2 raised (MR-4, MR-5, MR-9).
- The qualitative gap is mostly Clarity, Risk Coverage and Invariant coverage (Variant 2 gives no fixes, no mitigation, no collection or count analysis). The quantitative gap is mostly requirement coverage (7 versus 4 of 12).

## Selection Rationale

Variant 1 (reviewer-1 card, sonnet:analyzer) is selected as the base. Debate evidence: both advocates agreed that Variant 1's F1, F2, F3, F4 and F5 are real defects (F5 raised to Blocking (Decision), F3 lowered to Medium, F2 narrowed), that F7 stands as Medium, and that F6 stands only in narrowed form; the Variant 2 advocate conceded F4 (coverage matrix) is not a plan defect and the Variant 1 advocate conceded F8 is not a defect. Variant 1 also quotes repository evidence the Variant 2 card never read (test helper lines, `SKILL.md:100`), which is what let both advocates re-verify it.

### Strengths to Preserve from Base
1. One finding per defect with a grade, plan or spec citation, a quote and (for F1 to F3) a fix, in a form that maps one to one onto the merged list.
2. Repository-level evidence (`tests/skills/test_release_testing_protocol.py:81`, `:1012`, `SKILL.md:100`, `docs/developer-guide/release-pipeline.md:107`).
3. The consistent `Blocking (Decision|Missing)` / `Medium` / `Note` wording.

### Strengths to Incorporate from Non-Base Variants
1. From Variant 2, F2: the task-ordering defect (Task 5 acceptance needs spec test 3 that Task 6 writes; Task 6 acceptance needs a text ban that Task 7 satisfies). Variant 1 missed it. Debate settled it as two findings (MR-4 and MR-5), both Blocking (Decision).
2. From Variant 2, F3: the conditional installer edit outside the allowed set. Variant 1 missed it. Debate settled it as Medium (MR-9); one advocate argued Blocking (Decision).
3. From Variant 2, F1 wording: it is the same defect as Variant 1's F4 and is merged with it (MR-1).
4. From the debate: the role-argument text defect (MR-12, raised by the Variant 2 advocate, confirmed by the fault-finder) and the refusal-token loop defect (MR-7, found by the fault-finder, verified by the orchestrator against `tests/skills/test_release_testing_protocol.py:56-60`, `:936-937`).
