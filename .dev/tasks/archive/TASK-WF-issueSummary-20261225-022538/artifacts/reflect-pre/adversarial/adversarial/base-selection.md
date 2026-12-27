# Base Selection Report

Variant 1 is the analyzer card (sonnet:analyzer). Variant 2 is the qa card (haiku:qa).

## Quantitative Scoring (50% weight)

A script counted the ids, terms, references and headings in the two card files. The contradiction counts come from reading, starting from the contradictions listed in `diff-analysis.md`. The combined scores appear only in the validated block below.

| Metric | Weight | Variant 1 (sonnet:analyzer) | Variant 2 (haiku:qa) |
|--------|--------|-------------------|-------------------|
| requirement_coverage | 0.30 | 0.2222 (6 of 27 source ids: REQ-716003, 005, 012, 014, 016, 017) | 0.0741 (2 of 27: REQ-716005, 014) |
| internal_consistency | 0.25 | 1.0 (0 contradictions among its claims) | 1.0 (0 contradictions; the one candidate, X-004, is a label beside a grade and both advocates cleared it) |
| specificity_ratio | 0.15 | 1.0 (32 concrete sentences or cells, 0 vague terms) | 1.0 (24 concrete, 0 vague) |
| dependency_completeness | 0.15 | 1.0 (18 of 18 uses of an F number resolve) | 1.0 (6 of 6 resolve) |
| section_coverage | 0.15 | 0.25 (1 H2 section of a maximum of 4) | 1.0 (4 H2 sections) |

What to know about these numbers:

- **Requirement coverage is low for both by nature.** A review card cites a requirement only where it finds a fault, so this metric counts cited ids and does not measure how much of the plan was reviewed.
- **Two keyword matches were left out.** The protocol also counts any three consecutive words shared with a requirement title. That gave Variant 1 two more hits, "of the coordinator" (REQ-716024) and "a test that" (REQ-716025), which are filler and not coverage. Counting them would raise its combined score by 0.0111. The selected base would not change.
- **Section coverage carries most of Variant 2's lead.** Variant 1 marks its parts with bold text and not headings, so it scores one section.

<!-- BEGIN VALIDATED SCORING -->
## Validated qualitative scoring

### Completeness (5 criteria)

| Criterion | Meaning | variant-1 verdict | variant-1 claim | variant-1 evidence | variant-2 verdict | variant-2 claim | variant-2 evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| COMP-1 | Covers all explicit requirements from source input | NOT MET | Coverage of all source requirements is not met in variant-1. | Line 25 says 'every spec item is covered by some task', but only 6 of 27 requirement ids are cited (lines 36 to 40) and no per-item check is shown. | NOT MET | Coverage of all source requirements is not met in variant-2. | The count in line 25 states an intent. The total of 27 adherent units was withdrawn in Round 2, and upheld defects in Tasks 3 and 5 are missing. |
| COMP-2 | Addresses edge cases and failure scenarios | MET | Edge cases and failure scenarios are addressed in variant-1. | Line 20: 'Deleting the screen read or the refused-connection clause later would still pass.' | MET | Edge cases and failure scenarios are addressed in variant-2. | Line 19 examines a session resumed with a Run still bound. |
| COMP-3 | Includes dependencies and prerequisites | MET | Dependencies and prerequisites are included in variant-1. | Line 28: 'Task 4 depends on Task 2, so their two edits to the result-block reference do not collide.' | MET | Dependencies and prerequisites are included in variant-2. | Line 33: 'Checked the task dependencies, relevant existing test helpers, template deletion references, generated-copy handling'. |
| COMP-4 | Defines success/completion criteria | NOT MET | Completion criteria are not defined in variant-1. | Line 15 repairs one of six findings. It is a remedy, not a statement of when the plan would pass, so the criterion is not shown. | NOT MET | Completion criteria are not defined in variant-2. | No evidence found; searched the header, Deviations, Adherence summary and Notes: a verdict is given (line 13) but not what would change it. |
| COMP-5 | Specifies what is explicitly out of scope | MET | What was left out of the review is stated in variant-1. | Line 30: 'I ran no tests (read-only), did not read issue 786 on GitHub, and did not read the whole of the worker-rules test file.' | MET | Exclusions are stated in variant-2. | Line 29: 'The deliberate absence of a live restart test is not a finding.' |
| Subtotal |  | 3/5 |  |  | 3/5 |  |  |

### Correctness (5 criteria)

| Criterion | Meaning | variant-1 verdict | variant-1 claim | variant-1 evidence | variant-2 verdict | variant-2 claim | variant-2 evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| CORR-1 | No factual errors or hallucinated claims | NOT MET | Freedom from factual errors is not met in variant-1. | Line 18 calls `.dev/decisions/issue-716.jsonl:4` 'the recorded ruling'; it is a flagged unverified_source event, as its own advocate conceded in Round 1. | NOT MET | Freedom from factual errors is not met in variant-2. | Line 26 says 'Fully adherent at plan-review level: 27'; its own advocate withdrew that total in Round 2. |
| CORR-2 | Technical approaches are feasible with stated constraints | MET | The proposed repair is feasible in variant-1. | Line 15: the repair only edits two plan lines and the guide text, within what the plan may change. | NOT MET | No technical approach to judge is offered in variant-2. | No evidence found; searched lines 19 to 34 for a repair. Line 20 says only that the plan leaves 'no permitted cleanup step'. |
| CORR-3 | Terminology used consistently and accurately throughout | MET | Terminology is consistent in variant-1. | 'Blocking' and 'non-blocking' in lines 10 and 17 match the blocking flags in lines 35 to 40, and one severity scale is used. | NOT MET | Terminology is not accurate throughout in variant-2. | 'Drift' (line 21) is applied to a table in the reviewer's own brief, and 'Regression' (line 19) to a plan that has not been carried out. |
| CORR-4 | No internal contradictions (cross-validated with quantitative IC metric) | MET | No internal contradiction is present in variant-1. | Findings F1 to F6 in lines 10 to 22 carry the same content and grade as rows F1 to F6 in lines 35 to 40. | MET | No internal contradiction is present in variant-2. | The two words are a label (line 20) and a grade (line 39) under reflect-reviewer.md line 122. Both advocates accepted this in Round 2, and advocate 1 withdrew the criticism. |
| CORR-5 | Claims supported by evidence or rationale within the document | MET | Findings are supported by evidence in variant-1. | Lines 11 to 13 cite SKILL.md:15, refs/watch.md:1-12, plan lines 20, 111 and 114, and commands.md:559 for F1. | MET | Findings are supported by evidence in variant-2. | Line 20 cites Makefile:128-141, Makefile:196-207 and plan line 101. |
| Subtotal |  | 4/5 |  |  | 2/5 |  |  |

### Structure (5 criteria)

| Criterion | Meaning | variant-1 verdict | variant-1 claim | variant-1 evidence | variant-2 verdict | variant-2 claim | variant-2 evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| STR-1 | Logical section ordering (prerequisites before dependents) | MET | Section order is logical in variant-1. | Verdict (line 8), blocker (10), weaknesses (17), checks passed (24), limits (30), then the data block (32). | MET | Section order is logical in variant-2. | Header and verdict (lines 8 to 13), Deviations (15), Adherence summary (23), Notes (31), Findings block (36). |
| STR-2 | Consistent hierarchy depth (no orphaned subsections) | NOT MET | Hierarchy depth is not consistent in variant-1. | No level is skipped, but the review body has no heading while the data block has one (line 32). Both advocates preferred the other card on S-001 for this reason. | MET | Hierarchy depth is consistent in variant-2. | Four H2 sections under one H1 (lines 6, 15, 23, 31, 36). |
| STR-3 | Clear separation of concerns between sections | MET | Concerns are separated in variant-1. | Blocking (line 10), non-blocking (17), consistent (24) and not checked (30) are kept apart. | MET | Concerns are separated in variant-2. | Findings, counts and limits each have their own section (lines 15, 23, 31). |
| STR-4 | Navigation aids present (table of contents, cross-references, or index) | MET | Cross-references are present in variant-1. | The ids F1 to F6 link the prose (lines 10 to 22), the data block (35 to 40) and the calibration (48). | MET | Navigation aids are present in variant-2. | The numbered table (lines 17 to 21) gives a location and evidence column for each finding. |
| STR-5 | Follows conventions of the artifact type | NOT MET | The review card format is not followed in variant-1. | No evidence found; searched the whole card for the Deviations table, header block and Adherence summary that reflect-reviewer.md lines 73 to 99 ask for. | MET | The review card format is followed in variant-2. | The header, Deviations table, Adherence summary and Notes match reflect-reviewer.md lines 73 to 99. |
| Subtotal |  | 3/5 |  |  | 5/5 |  |  |

### Clarity (5 criteria)

| Criterion | Meaning | variant-1 verdict | variant-1 claim | variant-1 evidence | variant-2 verdict | variant-2 claim | variant-2 evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| CLR-1 | Unambiguous language (no "should consider", "might", "as appropriate") | MET | Language is unambiguous in variant-1. | Line 8: 'One defect blocks. Task 5 makes the user guide keep a false statement about one of the coordinator skill's steps.' | MET | Language is unambiguous in variant-2. | Line 13: 'FAIL, two blocking findings and one non-blocking note.' |
| CLR-2 | Concrete rather than abstract (specific actions, not general principles) | MET | Statements are concrete in variant-1. | Line 26: 'The command table goes from 3 rows to 6, under the limit of 12.' | MET | Statements are concrete in variant-2. | Line 20 names the command that only copies, the check that fails and the leftover file. |
| CLR-3 | Each section has a clear purpose statement or can be summarized in one sentence | MET | Each part has a clear purpose in variant-1. | The lead-ins 'Non-blocking weaknesses' (17), 'Checked and found consistent' (24) and 'Not checked' (30) state each part's purpose. | MET | Each section has a clear purpose in variant-2. | The headings 'Deviations', 'Adherence summary' and 'Notes' (lines 15, 23, 31) each hold one kind of content. |
| CLR-4 | Acronyms and domain terms defined on first use | NOT MET | Domain terms are not all explained in variant-1. | Some terms are explained (line 10), but 'Run', the central term of F2 and F5, is not. The criterion asks for terms to be defined on first use. | NOT MET | Domain terms are not all explained in variant-2. | 'Run' in 'already-bound Run' (line 19) and the category words are never explained. |
| CLR-5 | Actionable next steps or decision points clearly identified | MET | A next step is identified in variant-1. | Line 15 starts 'Fix:' and names the edits. | NOT MET | Next steps are not identified in variant-2. | No evidence found; searched lines 13 to 34. Line 19 is marked 'Blocking (Decision)' but names no decision to take. |
| Subtotal |  | 4/5 |  |  | 3/5 |  |  |

### Risk Coverage (5 criteria)

| Criterion | Meaning | variant-1 verdict | variant-1 claim | variant-1 evidence | variant-2 verdict | variant-2 claim | variant-2 evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| RISK-1 | Identifies at least 3 risks with probability and impact assessment | NOT MET | Three risks with probability and impact are not given in variant-1. | No evidence found; searched lines 10 to 22 and 34 to 41: severity stands for impact, but no probability is given. | NOT MET | Three risks with probability and impact are not given in variant-2. | No evidence found; searched lines 17 to 21: the three rows carry a severity but no probability. |
| RISK-2 | Provides mitigation strategy for each identified risk | NOT MET | A mitigation for each risk is not given in variant-1. | Only F1 has a fix (line 15); F2 to F6 (lines 18 to 22) have none. | NOT MET | A mitigation for each risk is not given in variant-2. | No evidence found; searched lines 19 to 21 and 38 to 40 for a remedy. |
| RISK-3 | Addresses failure modes and recovery procedures | NOT MET | Failure modes with recovery are not covered in variant-1. | The restart recovery that Task 2 plans is not examined; line 21 says 'The outcome is the same when a Run is bound.' | MET | Failure and recovery are addressed in variant-2. | Line 19: `run-use` restores the session's binding, and the existing rule 'requires that command after every restart or resume'. |
| RISK-4 | Considers external dependencies and their failure scenarios | MET | External dependencies and their failures are considered in variant-1. | Line 19: the coordinator must probe the worker's proxy port when a connection is refused, but nothing says where to find it. | MET | Outside dependencies and their failures are considered in variant-2. | Line 20 traces the repository's sync command, which the plan relies on and does not change. |
| RISK-5 | Includes monitoring or validation mechanism for risk detection | MET | Validation mechanisms are assessed in variant-1. | Line 20 tests whether the planned check would notice a deleted clause. | MET | Validation mechanisms are assessed in variant-2. | Line 19: 'Task 2's word-order tests can pass while this required restart behavior is absent.' |
| Subtotal |  | 2/5 |  |  | 3/5 |  |  |

### Invariant & Edge Case Coverage (5 criteria)

| Criterion | Meaning | variant-1 verdict | variant-1 claim | variant-1 evidence | variant-2 verdict | variant-2 claim | variant-2 evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| INV-1 | Addresses boundary conditions for collections (empty, single-element, maximum size) | MET | Collection limits are addressed in variant-1. | Line 26: six rows 'under the limit of 12'. | NOT MET | Collection limits are not addressed in variant-2. | No evidence found; searched lines 13 to 34 for empty, single or maximum-size cases. |
| INV-2 | Handles state variable interactions across component boundaries | NOT MET | State across component boundaries is not handled in variant-1. | Line 21 looks at which Run is used and misses that a resumed session must rebind to it. | MET | State across component boundaries is handled in variant-2. | Line 19 separates a Run that Orca still shows as bound from the session's restored binding. |
| INV-3 | Identifies guard condition gaps (missing validation, unguarded type assumptions) | MET | Guard gaps are identified in variant-1. | Line 21: `run-list` is run only when no Run is bound, though the worker rules ask for both commands before a worker start. | MET | Guard gaps are identified in variant-2. | Line 38: 'the proposed static checks can pass without that behavior.' |
| INV-4 | Covers count divergence scenarios (off-by-one, inclusive/exclusive ranges) | MET | Count checks are covered in variant-1. | Line 25: 'The counts 15, 2, 9 and 1 match the accuracy check and add up to 27'. | MET | Count divergence is covered in variant-2. | Line 25 explains why its unit count is 30 and not 27. |
| INV-5 | Considers interaction effects when features or components combine | MET | Effects between tasks are considered in variant-1. | Line 28 checks that the edits of Tasks 2 and 4 to the same file do not collide. | MET | Effects between components are considered in variant-2. | Line 20 combines a deletion, a copy-only sync and a two-way comparison to show the check must fail. |
| Subtotal |  | 4/5 |  |  | 4/5 |  |  |

### Qualitative summary and combined scores

| Candidate | Total MET | Denominator | Qualitative | Quantitative | Combined |
| --- | --- | --- | --- | --- | --- |
| variant-1 | 20 | 30 | 0.66666666666666663 | 0.65416666666666667 | 0.66041666666666665 |
| variant-2 | 20 | 30 | 0.66666666666666663 | 0.72222222222222221 | 0.69444444444444442 |

### Edge Case Floor Check

| Candidate | Invariant subtotal | Eligible |
| --- | --- | --- |
| variant-1 | 4/5 | true |
| variant-2 | 4/5 | true |

Floor suspended: false
Floor warning: None

### Selected base

variant-2
<!-- END VALIDATED SCORING -->

## Position-Bias Mitigation

Pass 1 read the variants in the order 1, 2 and judged each card on its own text. Pass 2 checked each card against the files and the debate record, and its verdicts were gone through again in the order 2, 1, with no change. One judge made both passes in one sitting, so they are not two independent opinions and protect only weakly against position bias.

| Criterion | Variant | Pass 1 | Pass 2 | Agreement | Final |
|-----------|---------|--------|--------|-----------|-------|
| COMP-4 | Variant 1 | MET | NOT MET | DISAGREE | NOT MET: a remedy for one finding is not a completion criterion |
| STR-2 | Variant 1 | MET | NOT MET | DISAGREE | NOT MET: the review body has no heading while the data block has one |
| CLR-4 | Variant 1 | MET | NOT MET | DISAGREE | NOT MET: "Run" is never explained |
| COMP-1 | Variant 2 | MET | NOT MET | DISAGREE | NOT MET: the unit count is not backed by a list and its total was withdrawn |
| CORR-4 | Variant 2 | NOT MET | MET | DISAGREE | MET: the reviewer rules separate a label from a grade |

The other 55 of the 60 verdict pairs agree.

Disagreements re-evaluated: 5
Final verdicts changed from pass 1: 5 (each final verdict follows pass 2, the pass that checked the files)

## Margin and Tiebreaker

**Margin**: 3.4 percentage points in favour of Variant 2, below the 5-point threshold.
**Tiebreaker applied**: Yes, level 1 (debate performance).

- Points won outright among the 20 counted points: Variant 2 has 7 and Variant 1 has 4. That is 35% against 20%, more than 5 points apart, so level 1 decides.
- Levels 2 and 3 were not used. Level 2 (correctness criteria met) would have favoured Variant 1, 4 against 2.
- The score lead and the tiebreaker point the same way. The choice does not depend on the unresolved points C-002, C-003, C-004 and A-003: they have no winner, and none is counted for either card.

## Selected Base: Variant 2 (haiku:qa)

### Selection Rationale

Variant 2 is the better frame for one verdict card. It follows the review card format, states a FAIL verdict, and found the two blockers that Variant 1 missed: the resume rule (X-001) and the leftover generated template (X-002). Advocate 1 conceded both.

It is a frame and not the fuller review. Variant 1 has more surviving findings, the only written remedy and the clearer list of limits, so most of the merged content comes from it. Variant 2's third finding and its adherence total do not survive.

### Strengths to Preserve from Base
1. The header block and explicit verdict line (S-003), with a new count.
2. The two blocking findings with their mechanism: the resume rule (X-001) and the generated copy (X-002).
3. The headed sections and the evidence for each finding (S-001).
4. The scope readings: no live restart test is demanded, and done or dropped items are not to be rebuilt (U-011).

### Strengths to Incorporate from Non-Base Variants
1. From Variant 1 F1 (lines 10 to 15): the guide must not keep calling the built `watch` step a placeholder (U-001). Blocking.
2. From Variant 1 F4 (line 20): the typed-send test pins only the opening words (U-004). Blocking after the judge's ruling.
3. From Variant 1 F2, F3 and F5 (lines 18, 19 and 21): the Run id reason, the missing source for the proxy port and the skipped `run-list` (U-002, U-003, U-005). Not blocking, the first two in narrower wording.
4. From Variant 1 "Checked and found consistent" (lines 24 to 28): the named positive checks (S-004, U-010), with the template bullet corrected.
5. From Variant 1 "Not checked" (line 30): the named unread sources (C-006).
6. From Variant 1's fix line (line 15): the habit of giving a remedy (C-007), extended to every surviving finding.
