# Base Selection Report

Subject: two reviewer cards of one plan (`TASK-WF-designSpec-20261222-082824.md`) against its spec snapshot (`source.md`). V1 = reviewer 1, persona analyzer, verdict FAIL (`variant-1-original.md`). V2 = reviewer 2, persona qa, verdict PASS (`variant-2-original.md`). Candidate manifest: `candidate-inputs.json` (`["V1","V2"]`, saved before evaluation). Scoring record: `scoring-record.json`.

## Quantitative Scoring (50% weight)

Source: `scoring/quant.json`, method and sensitivity in `scoring/quant-method.md`, counts in `scoring/quant/detail.json` (produced by `scoring/quant/quant.py`, deterministic). `quant_score = RC*0.30 + IC*0.25 + SR*0.15 + DC*0.15 + SC*0.15`. The `quant_score` row is the value the validated block below carries as "Quantitative".

| Metric | Weight | Variant V1 (FAIL card) | Variant V2 (PASS card) |
|--------|--------|-------------------|-------------------|
| requirement_coverage | 0.30 | 0.933333333 (5 card obligations; obligation (b) 2 of 3 items, because note 3 cites reader code but no plan line) | 1.0 (all 5 obligations; F1 cites spec and plan lines) |
| internal_consistency | 0.25 | 1.0 (0 of 44 scorable claims faulted by an X row) | 0.842105263 (3 of 19 claims faulted: X-001, X-002, X-004) |
| specificity_ratio | 0.15 | 1.0 (37 concrete, 0 vague) | 1.0 (6 concrete, 0 vague) |
| dependency_completeness | 0.15 | 1.0 (no internal references, nothing dangling) | 1.0 (1 of 1 resolved: "the nested file named above") |
| section_coverage | 0.15 | 1.0 (2 of 2 H2 sections) | 1.0 (2 of 2 H2 sections) |
| **quant_score** | | **0.98** | **0.960526316** |

Limits recorded by the quantitative step: SR and DC do not separate the cards; under the alternative SR reading (concrete / all substantive statements) the scores would be V1 0.956136 and V2 0.857895, which does not change the order. The IC attribution rests on the diff-analysis prose.

## Qualitative Scoring (50% weight) — Additive Binary Rubric

<!-- BEGIN VALIDATED SCORING -->
## Validated qualitative scoring

### Completeness (5 criteria)

| Criterion | Meaning | V1 verdict | V1 claim | V1 evidence | V2 verdict | V2 claim | V2 evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| COMP-1 | Covers all explicit requirements from source input | MET | Covers all explicit requirements from source input is met in V1 | 'Source-to-plan coverage: all ten scope files and every edit in source sections 5, 7 and 8 have a task. Section 6 (the tiers prose and its guards) and the section 8 gates are also covered.' It also checks rule L4 against source.md:48 (verified: source.md:48 says 'the non-wrapper level-2 headings after Priority'). | NOT MET | Covers all explicit requirements from source input is not met in V2 | Says 'I checked the planned test groups, deliberately broken examples, old-layout reader cases, template edits ...' but never tests rule L4 ('non-wrapper level-2 headings after Priority', source.md:48) against plan lines 21, 34, 123, 136, which drop the level; ISSUE-FULL.md has ### headings at 267-301 after ## Pick-up note. Searched card_text and findings block for 'level' or L4: none. |
| COMP-2 | Addresses edge cases and failure scenarios | MET | Addresses edge cases and failure scenarios is met in V1 | Finding 1: 'An implementer who counts every level makes the FULL T-real case fail after Task 8. The Task 9 "all 28 items passed" check then also fails.' Note 3 flags the edge row full_style_nested_criteria. | NOT MET | Addresses edge cases and failure scenarios is not met in V2 | No failure scenario of the plan is described; the only finding is about the coverage record. Searched '## Deviations and gaps', the checked paragraph and the findings block. |
| COMP-3 | Includes dependencies and prerequisites | MET | Includes dependencies and prerequisites is met in V1 | Finding 1 traces the dependency chain: 'Affected action: writing layout_problems (Task 1), the "extra heading after Priority" mutation (Task 3, plan line 61), and the Task 7 and Task 8 acceptance checks', and the downstream Task 9 check. | NOT MET | Includes dependencies and prerequisites is not met in V2 | No task dependency, precondition or downstream effect is discussed. Searched all of card_text. |
| COMP-4 | Defines success/completion criteria | MET | Defines success/completion criteria is met in V1 | Each graded finding states the repair that clears it: 'Correcting it: add "level-2" to Task 1, to Constraints and to the two acceptance lines' and 'change to "written and run red before any template edit". No acceptance check changes.' | NOT MET | Defines success/completion criteria is not met in V2 | F1 says only 'Correcting this changes the completeness of the coverage evidence' without stating what a complete record must hold or what makes the plan done. Searched card_text. |
| COMP-5 | Specifies what is explicitly out of scope | MET | Specifies what is explicitly out of scope is met in V1 | States the review's limit: 'Not verified: the 28-item and 5-failure red-run counts, which are predictions the plan turns into a stop rule.' | MET | Specifies what is explicitly out of scope is met in V2 | 'No tests were run in this read-only review. The predicted test counts and final change size still require execution evidence.' |
| Subtotal |  | 5/5 |  |  | 1/5 |  |  |

### Correctness (5 criteria)

| Criterion | Meaning | V1 verdict | V1 claim | V1 evidence | V2 verdict | V2 claim | V2 evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| CORR-1 | No factual errors or hallucinated claims | NOT MET | No factual errors or hallucinated claims is not met in V1 | Most cites check out against live files (ISSUE-FULL.md ## Pick-up note at 265 with ### at 267, 271, 278, 293, 297, 301; plan 21, 26, 34, 123, 136; ISSUE-STANDARD.md 7-13 and 56; G01 268/270; ask_format.py:32). But finding 2 says 'the next bullet says the coordinator stages'; plan line 27 (next bullet) is the evidence rule and the staging sentence is at plan line 20. The headline 'cannot pass' is also stronger than the conditional mechanism the body gives. | NOT MET | No factual errors or hallucinated claims is not met in V2 | Its cites are accurate (coverage-matrix.json exists at the nested path; source.md:28, :52, :66, :93 and plan 22, 34, 61, 159 hold what it says), but its central claim 'I found no blocking plan defect' is contradicted by the live files: plan 136 requires 'Pick-up note' to be the only non-wrapper heading after ## Priority while ISSUE-FULL.md keeps ### headings at 267, 271, 278, 293, 297, 301 after line 265. |
| CORR-2 | Technical approaches are feasible with stated constraints | MET | Technical approaches are feasible with stated constraints is met in V1 | The proposed repair is a wording change in named places: 'add "level-2" to Task 1, to Constraints and to the two acceptance lines', consistent with source.md:48 and the reader's _classify returning the level (issue_criteria.py:173-181). | NOT MET | Technical approaches are feasible with stated constraints is not met in V2 | Its approach is to execute the plan unchanged ('It does not block execution'); as written, the Task 8 acceptance sentence (plan 136) conflicts with source.md:48 and the FULL template, so the recommended path does not hold without a wording repair. |
| CORR-3 | Terminology used consistently and accurately throughout | NOT MET | Terminology used consistently and accurately throughout is not met in V1 | Severity terms clash: finding 2 is headed 'Medium' in the prose but graded "severity":"MAJOR" in the findings block; finding 1 is 'Blocking (Decision)' in prose and MAJOR plus blocking:true in the block; finding 3 'Note' has no block row. | MET | Terminology used consistently and accurately throughout is met in V2 | One finding, labelled 'Note, non-blocking' in prose and 'MINOR', 'blocking':false in the block; 'coverage matrix', 'coverage file' and 'coverage evidence' all refer to the one named file. |
| CORR-4 | No internal contradictions (cross-validated with quantitative IC metric) | NOT MET | No internal contradictions is not met in V1 | Prose 'Medium: the plan asks for a commit' versus block F2 'severity':'MAJOR'. Headline 'cannot pass ... as written' versus body 'An implementer who counts every level makes the FULL T-real case fail', which is conditional. | MET | No internal contradictions is met in V2 | Headline 'the coverage evidence has omissions, but the plan already includes the missing obligations' matches F1 ('Correcting this changes the completeness of the coverage evidence, not the planned implementation') and the block claim. |
| CORR-5 | Claims supported by evidence or rationale within the document | MET | Claims supported by evidence or rationale within the document is met in V1 | Every finding cites file:line with quotes, e.g. source.md:48, plan lines 21, 34, 123, 136, ISSUE-FULL.md 265-301, and the findings block carries a quote per citation. | NOT MET | Claims supported by evidence or rationale within the document is not met in V2 | Re-evaluated with both passes and the live files. The four F1 sub-claims are each supported by a spec line and a plan line (source.md:28/52/66/93 against plan 22, 34, 61, 159; verified in diff-analysis C-004). But the card's central verdict claims, 'I found no blocking plan defect' and 'I checked the planned test groups, deliberately broken examples, old-layout reader cases, template edits, preserved content, and existing test updates against the spec and relevant source', carry no citation or rationale for any listed area. The PASS verdict, the claim the card exists to support, is therefore unsupported within the document. |
| Subtotal |  | 2/5 |  |  | 2/5 |  |  |

### Structure (5 criteria)

| Criterion | Meaning | V1 verdict | V1 claim | V1 evidence | V2 verdict | V2 claim | V2 evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| STR-1 | Logical section ordering (prerequisites before dependents) | MET | Logical section ordering is met in V1 | Order is verdict line, '## Deviations and gaps' (Blocking, then Medium, then Note), 'What I checked, with no defect found', then '## Findings block'. | MET | Logical section ordering is met in V2 | Verdict line, then '## Deviations and gaps' (F1, then what was checked, then what was not run), then '## Findings block'. |
| STR-2 | Consistent hierarchy depth (no orphaned subsections) | MET | Consistent hierarchy depth is met in V1 | Two level-2 sections ('## Deviations and gaps', '## Findings block'); numbered findings 1-3 each with dash sub-bullets; the checked list is a bulleted block under the first section. No orphaned subsection. | MET | Consistent hierarchy depth is met in V2 | Two level-2 sections; F1 with four dash bullets; no orphaned subsection. |
| STR-3 | Clear separation of concerns between sections | MET | Clear separation of concerns between sections is met in V1 | Defects ('## Deviations and gaps' items 1-3) are separated from verified-clean checks ('What I checked, with no defect found') and from the machine-readable '## Findings block'. | MET | Clear separation of concerns between sections is met in V2 | The finding (F1 and its bullets), the review-scope paragraphs ('I checked ...', 'No tests were run ...') and the machine-readable '## Findings block' are separate. |
| STR-4 | Navigation aids present (table of contents, cross-references, or index) | MET | Navigation aids present is met in V1 | Cross-references to requirement IDs ('refs':['REQ-1301003','REQ-1301002']), to another card ('This agrees with the T1 card's F1'), and file:line pointers throughout. | MET | Navigation aids present is met in V2 | Prose 'F1.' matches block id 'F1'; refs ['REQ-1301002','REQ-1301003']; full path to the coverage file and file:line pointers. |
| STR-5 | Follows conventions of the artifact type | MET | Follows conventions of the artifact type is met in V1 | Reviewer-card fields (reviewer, reviewer_id, persona, verdict, card_text), a 'verdict: FAIL.' lead, a '## Deviations and gaps' section and a fenced findings-v2 block with id, severity, blocking, category, lens, claim, refs and citations. | MET | Follows conventions of the artifact type is met in V2 | Reviewer-card fields (reviewer, reviewer_id, persona, verdict, card_text), 'verdict: PASS.' lead, '## Deviations and gaps' and a fenced findings-v2 block with id, severity, blocking, category, lens, claim, refs, citations. |
| Subtotal |  | 5/5 |  |  | 5/5 |  |  |

### Clarity (5 criteria)

| Criterion | Meaning | V1 verdict | V1 claim | V1 evidence | V2 verdict | V2 claim | V2 evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| CLR-1 | Unambiguous language (no "should consider", "might", "as appropriate") | MET | Unambiguous language is met in V1 | Direct statements without hedges, e.g. 'The plan restates it without the level.' and 'Correcting it: add "level-2" to Task 1'. Searched for 'should consider', 'might', 'as appropriate': none. | MET | Unambiguous language is met in V2 | Plain assertions such as 'The coverage file ... does not separately represent these obligations' and 'It does not block execution.' Searched for 'should consider', 'might', 'as appropriate': none. |
| CLR-2 | Concrete rather than abstract (specific actions, not general principles) | MET | Concrete rather than abstract is met in V1 | Names exact lines and wording: 'In src/superclaude/core/ISSUE-FULL.md, ## Pick-up note (line 265) is followed by level-3 headings: ### Read this first (267) ...'. | MET | Concrete rather than abstract is met in V2 | Names the exact file '.dev/tasks/to-do/TASK-WF-designSpec-20261222-082824/artifacts/reflect-pre/artifacts/coverage-matrix.json' and four spec/plan line pairs. |
| CLR-3 | Each section has a clear purpose statement or can be summarized in one sentence | MET | Each section has a clear purpose statement is met in V1 | Headline 'verdict: FAIL. The plan's layout check never says it counts only level-2 headings ...'; 'What I checked, with no defect found:'; '## Findings block'. Each section reduces to one sentence. | MET | Each section has a clear purpose statement is met in V2 | 'verdict: PASS. I found no blocking plan defect; the coverage evidence has omissions ...'; F1 opens 'Note, non-blocking: the coverage matrix leaves out explicit parts of the spec.' |
| CLR-4 | Acronyms and domain terms defined on first use | NOT MET | Acronyms and domain terms defined on first use is not met in V1 | Uses 'rule L4', 'T-real', 'SHAPES', '_classify', '_BOLD_LINE', 'the T1 card's F1' and 'Blocking (Decision)' without defining them; searched the whole card_text for definitions: none. | MET | Acronyms and domain terms defined on first use is met in V2 | Describes obligations in plain words instead of internal codes, e.g. 'Using the reader to identify headings and criteria sections' and 'Starting each deliberately broken test example from an example already checked as valid'; REQ codes appear only in the block. |
| CLR-5 | Actionable next steps or decision points clearly identified | MET | Actionable next steps or decision points clearly identified is met in V1 | 'Correcting it: add "level-2" to Task 1, to Constraints and to the two acceptance lines.' and 'Correcting it: change to "written and run red before any template edit".' | NOT MET | Actionable next steps or decision points clearly identified is not met in V2 | No action is named: F1 says correcting the record 'does not block execution' but not who adds which rows; 'still require execution evidence' names no step. Searched card_text. |
| Subtotal |  | 4/5 |  |  | 4/5 |  |  |

### Risk Coverage (5 criteria)

| Criterion | Meaning | V1 verdict | V1 claim | V1 evidence | V2 verdict | V2 claim | V2 evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| RISK-1 | Identifies at least 3 risks with probability and impact assessment | NOT MET | Identifies at least 3 risks with probability and impact assessment is not met in V1 | Three items carry impact grades (Blocking, Medium, Note) and only note 3 has a likelihood word ('so this is low risk'); findings 1 and 2 give no probability. Searched findings 1-3 and the findings block. | NOT MET | Identifies at least 3 risks with probability and impact assessment is not met in V2 | One finding (F1, MINOR) with no probability; no other risk named. Searched card_text and block. |
| RISK-2 | Provides mitigation strategy for each identified risk | NOT MET | Provides mitigation strategy for each identified risk is not met in V1 | Re-evaluated with both passes and the live plan. Items 1 and 2 each end with a 'Correcting it:' line (add 'level-2' at plan 21, 34, 123, 136; 'written and run red'). Item 3, the Task 4 edge row full_style_nested_criteria, is an identified risk with no mitigation: it says only 'The reader's rules (issue_criteria.py:184-213) make ## Acceptance Criteria the natural choice, so this is low risk' and gives no correction. Live plan line 75 indeed names no opening criteria heading, and invariant-probe INV-018 shows the reader then returns zero items, so a correction was needed. The criterion requires a mitigation for each risk; one of three lacks it. | NOT MET | Provides mitigation strategy for each identified risk is not met in V2 | F1 gives no mitigation, only 'Correcting this changes the completeness of the coverage evidence, not the planned implementation'. Searched card_text. |
| RISK-3 | Addresses failure modes and recovery procedures | MET | Addresses failure modes and recovery procedures is met in V1 | Failure mode: 'makes the FULL T-real case fail after Task 8. The Task 9 "all 28 items passed" check then also fails.' Recovery: add 'level-2' to the four named places. | NOT MET | Addresses failure modes and recovery procedures is not met in V2 | No failure mode of the plan or of execution is described. Searched card_text and block. |
| RISK-4 | Considers external dependencies and their failure scenarios | MET | Considers external dependencies and their failure scenarios is met in V1 | Considers the reader module the test depends on: 'The plan tells the implementer to classify lines with the reader's _classify, which returns the heading level' and 'The reader's _BOLD_LINE does not match **Priority.** High: blocked'. | NOT MET | Considers external dependencies and their failure scenarios is not met in V2 | Mentions the reader only as a coverage item ('Using the reader to identify headings'), with no failure scenario for it. Searched card_text. |
| RISK-5 | Includes monitoring or validation mechanism for risk detection | MET | Includes monitoring or validation mechanism for risk detection is met in V1 | 'Not verified: the 28-item and 5-failure red-run counts, which are predictions the plan turns into a stop rule.' names the plan's stop rule as the detection mechanism. | MET | Includes monitoring or validation mechanism for risk detection is met in V2 | 'The predicted test counts and final change size still require execution evidence.' names execution evidence as the check still to be done. |
| Subtotal |  | 3/5 |  |  | 1/5 |  |  |

### Invariant & Edge Case Coverage (5 criteria)

| Criterion | Meaning | V1 verdict | V1 claim | V1 evidence | V2 verdict | V2 claim | V2 evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| INV-1 | Addresses boundary conditions for collections (empty, single-element, maximum size) | MET | Addresses boundary conditions for collections is met in V1 | 'The folder glob issue-*-*.md matches exactly the four create templates.' 'ISSUE-BACKLOG.md has only the four ## headings' (verified: lines 15, 18, 21, 24). 'all four have a single ## Priority'. | NOT MET | Addresses boundary conditions for collections is not met in V2 | Mentions the 20,000-character check only as a matrix omission ('Checking the actual whole-line heading against the 20,000-character limit'), with no analysis of its boundary; no empty/single/maximum case examined. Searched card_text. |
| INV-2 | Handles state variable interactions across component boundaries | MET | Handles state variable interactions across component boundaries is met in V1 | Traces the reader's _classify output (kind and level) into the test's layout_problems closing-set check, and the reader's _BOLD_LINE against the old-layout SHAPES row. | NOT MET | Handles state variable interactions across component boundaries is not met in V2 | No reader-to-test interaction analysed (e.g. what _classify returns and how the checker uses it). Searched card_text. |
| INV-3 | Identifies guard condition gaps (missing validation, unguarded type assumptions) | MET | Identifies guard condition gaps is met in V1 | Finding 1 is a missing guard: the plan's closing-set check lacks the level-2 filter of source.md:48, so ### headings after ## Pick-up note are counted. | NOT MET | Identifies guard condition gaps is not met in V2 | Misses the missing level-2 guard on the closing-set check (source.md:48 vs plan 21, 34, 123, 136); names no other guard gap. Searched card_text and block. |
| INV-4 | Covers count divergence scenarios (off-by-one, inclusive/exclusive ranges) | MET | Covers count divergence scenarios is met in V1 | 'The 19 and 28 item counts add up.' 'Done when appears on lines 6, 10 (twice), 96 and 222' (verified in ISSUE-FULL.md). 'Not verified: the 28-item and 5-failure red-run counts'. | NOT MET | Covers count divergence scenarios is not met in V2 | Only notes 'The predicted test counts ... still require execution evidence'; does not check the 19/28/5/23 arithmetic or any off-by-one. Searched card_text. |
| INV-5 | Considers interaction effects when features or components combine | MET | Considers interaction effects when features or components combine is met in V1 | 'The byte-identity pin and the non-empty-line-under-heading pin (tests/cli/test_issue_body_templates.py:44-47, :93-96) are satisfied by the plan's spacing rules' and 'The ISSUE-TIERS.md guards (:253-293) fit the Task 9 prose' (both verified). | NOT MET | Considers interaction effects when features or components combine is not met in V2 | No interaction between template edits and existing pins or between the new test and the reader is examined. Searched card_text. |
| Subtotal |  | 5/5 |  |  | 0/5 |  |  |

### Qualitative summary and combined scores

| Candidate | Total MET | Denominator | Qualitative | Quantitative | Combined |
| --- | --- | --- | --- | --- | --- |
| V1 | 24 | 30 | 0.80000000000000004 | 0.97999999999999998 | 0.89000000000000001 |
| V2 | 13 | 30 | 0.43333333333333335 | 0.96052631600000005 | 0.69692982466666664 |

### Edge Case Floor Check

| Candidate | Invariant subtotal | Eligible |
| --- | --- | --- |
| V1 | 5/5 | true |
| V2 | 0/5 | false |

Floor suspended: false
Floor warning: None

### Selected base

V1
<!-- END VALIDATED SCORING -->

**Scoring record validation**: render step `uv run --no-project --no-sync python -I ~/.claude/skills/sc-adversarial-protocol/scripts/validate_scoring.py scoring-record.json --candidates candidate-inputs.json --render-report` exited 0 (output kept at `scoring/rendered-block.md` and pasted above unchanged). Final gate: the same command with `--report base-selection.md` in place of `--render-report`; its stdout is saved as `validated-scoring.json` only on exit 0.

## Position-Bias Mitigation

Pass 1 evaluated V1 then V2; pass 2 evaluated V2 then V1 (`scoring/pass-1.json`, `scoring/pass-2.json`). Both passes hold all 30 IDs for both variants. Pass totals: V1 25 then 24 MET; V2 14 then 13 MET. Agreed verdicts were kept unchanged; each disagreement was re-evaluated against both pass evidences, the card text and the live repo, and the re-evaluation is recorded in the `reconciliation` rows of `scoring-record.json`.

| Criterion | Variant | Pass 1 | Pass 2 | Agreement | Final |
|-----------|---------|--------|--------|-----------|-------|
| RISK-2 | V1 | MET | NOT MET | DISAGREE | NOT MET: items 1 and 2 carry "Correcting it:" lines, but item 3 (the `full_style_nested_criteria` edge row) is an identified risk with no mitigation, only "so this is low risk"; live plan line 75 names no opening heading and invariant-probe INV-018 shows the reader then returns zero items |
| CORR-5 | V2 | MET | NOT MET | DISAGREE | NOT MET: the four F1 sub-claims are cited, but the PASS verdict's support ("I found no blocking plan defect", "I checked the planned test groups ... template edits ...") carries no citation or rationale for any listed area |

Disagreements re-evaluated: 2 (V1 RISK-2, V2 CORR-5)
Final verdicts changed: 2 relative to pass 1 (both MET to NOT MET); 0 relative to pass 2.
Both disagreements sit outside Invariant & Edge Case Coverage, so neither touches the floor check.

## Combined Scoring

`variant_score = 0.50 × quant_score + 0.50 × qual_score`. The per-variant quantitative, qualitative and combined values are in the validated block above (section "Qualitative summary and combined scores") and are not repeated here.

| Variant | Debate points won (S, C, X; 18 debated) | Eligible as base |
|---------|--------------------------------|------------------|
| V1 (FAIL card) | 14: S-003, S-005, S-006, S-007, C-001, C-002, C-003, C-005, C-006, C-007, X-001, X-002, X-003, X-004 (overall) | yes (see floor check in the block) |
| V2 (PASS card) | 2: S-004, C-004 (plus X-004 locally only); S-001 and S-002 went to neither | no (see floor check in the block) |

**Margin**: 0.193070175 (19.3 percentage points, V1 over V2), above the 0.05 threshold.
**Tiebreaker applied**: No. The margin exceeds 0.05, and V2 is ineligible under the edge case floor, so V1 is the only eligible variant and no tiebreaker step is reached. For the record, the first tiebreaker (debate points, `debate-transcript.md` Scoring Matrix) would also favour V1, 14 to 2.

## Selected Base: Variant V1 (reviewer 1, persona analyzer, FAIL card)

### Selection Rationale

V1 is the only eligible variant: V2 meets none of the five invariant criteria (it never examines heading levels, counts, guards or how the templates and the checker interact), so the edge case floor excludes it, and the floor is not suspended because V1 meets all five. V1 also leads on both layers combined by 0.193070175, a gap driven by the qualitative layer; the quantitative layer is close (V1 slightly ahead, V2 losing on internal consistency because its PASS headline is contradicted by the live files).

On substance the debate converged on V1 (14 of 18 debated points; both advocates end at a FAIL verdict). V1's central finding is verified against the live repo: `source.md:48` limits rule L4 to "non-wrapper level-2 headings after Priority", the plan restates it without the level at lines 21, 34, 123 and 136, and `src/superclaude/core/ISSUE-FULL.md` has `## Pick-up note` at 265 followed by six `###` headings (267, 271, 278, 293, 297, 301), so the plan's Task 8 acceptance sentence conflicts with the FULL template as written. V1's second finding (plan line 26 "committed red" adds a commit step absent from `source.md:97`) is also true, and invariant-probe INV-011 shows it also conflicts with the launch rule. V2's PASS rests on the premise "I found no blocking plan defect", which the debate withdrew.

### Strengths to Preserve from Base

1. The FAIL verdict and the level-2 finding (V1 item 1, findings-block F1): `source.md:48` against plan 21, 34, 123, 136 and the six `###` headings under `## Pick-up note` in `ISSUE-FULL.md` (diff points C-001, C-002, X-001, X-002).
2. The concrete repair wording at named places: add "level-2" to Task 1, Constraints and the Task 7 and Task 8 acceptance lines (C-006, U-003).
3. The "committed red" finding (V1 item 2, F2) with its fix "written and run red", graded down to a Note per the debate (C-003, X-003).
4. The cited "What I checked, with no defect found" list (template phrases and line positions, Lite and create templates, test pins, reader rows, Tasks 11 and 12) and the explicit "Not verified" line for the 28 and 5 red-run counts (S-006, C-005, U-005).
5. Verbatim `quote` fields on every findings-block citation and the specific category tags `unpassable-check` and `contradiction` (S-005, S-007).
6. Note 3 on the Task 4 edge row `full_style_nested_criteria` (U-006), with the repair added below.

### Strengths to Incorporate from Non-Base Variants

From V2 (F1, "Deviations and gaps"), add as Notes, non-blocking, because each obligation is already carried by the plan and only the coverage record (`artifacts/reflect-pre/artifacts/coverage-matrix.json`) omits it (C-004, U-007, U-009; verified in `diff-analysis.md`):

1. Note: the coverage record has no row for the out-of-scope list kept byte-identical (spec `source.md:28`; plan line 22).
2. Note: the coverage record has no row for the primary instruction to classify heading and criteria lines with the reader (spec `source.md:52`; plan line 34); it records only the decision's label and its fallback.
3. Note: the coverage record has no row for starting each deliberately broken test example from an example first checked as valid (spec `source.md:66`; plan line 61).
4. Note: the coverage record omits the whole-line heading check against the 20,000-character limit (spec `source.md:93`; plan line 159).

Do not import V2's blanket "the plan already includes the missing obligations" or its PASS verdict; both were dropped in the debate (X-004 holds only for these four items).

### Base Weaknesses to Repair

1. Misplaced line cite: V1 item 2 says "the next bullet says the coordinator stages". In the live plan the bullet after line 26 (line 27) is the evidence rule; the staging sentence ("The coordinator stages `.dev/tasks`.") is at plan line 20. Replace "the next bullet" with "plan line 20" (CORR-1 evidence; debate merged finding 8).
2. Label mismatch: V1 item 2 is headed "Medium" in the prose but graded `"severity":"MAJOR"` in findings-block F2. Make the two agree; per the debate the finding is now a Note, so grade it as a Note in prose and lower the block severity to match (S-004, CORR-3, CORR-4).
3. Standard-template bold-label risk added in the debate: besides the `###` headings, a whole-line bold label sits after the Priority position at `ISSUE-FULL.md:284` and `ISSUE-STANDARD.md:66`, and the reader's `_classify` returns kind and level (`issue_criteria.py:173-181`). The card's "only FULL is affected" claim is therefore incomplete. Restate the repair as "count only level-2 (`##`) headings, not `###` and not whole-line bold labels" in plan lines 21, 34, 123 and 136, and record the STANDARD case as a conditional risk, not an observed failure (C-007, invariant-probe INV-001; debate merged findings 1 and 2).
4. Note 3 has no mitigation (the RISK-2 reconciliation): add "name the opening criteria heading (for example `## Acceptance Criteria`) in the `full_style_nested_criteria` row at plan line 75" (invariant-probe INV-018).
5. Headline wording: soften "cannot pass ... as written" to "conflicts with the written acceptance check", as both advocates agreed (C-001).
