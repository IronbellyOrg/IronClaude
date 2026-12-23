# Base Selection: two reviewer cards (second review, regenerated plan TASK-WF-designSpecR1-20261222-230129)

## Metadata

- Candidates (input order): `reviewer-1-card` (variant 1, analyzer on the sonnet class, `variant-1-original.md`) and `reviewer-2-card` (variant 2, qa on the haiku class, `variant-2-original.md`).
- Source: the plan under review and its spec, `.dev/tasks/to-do/TASK-WF-designSpecR1-20261222-230129/source.md` (spec plus the closing Revision 1 section).
- Inputs to this step: both cards, `diff-analysis.md`, the Round 1 and Round 2 debate files, `invariant-probe.md`, `quant-scores.json`, `scoring-pass1.json`, `scoring-pass2.json`, `reconcile-output.json`, `candidate-inputs.json`, `scoring-record.json`.
- Debate result entering this step: 17 of 20 points agreed after Round 2 (85.0 percent; threshold 80 percent), every taxonomy level covered; three points stayed split (C-013, X-003, A-002).
- Invariant gate: Round 2.5 found 4 HIGH unaddressed items (INV-005, INV-006, INV-007, INV-022). They do not change the ranking below; they are resolved in the refactor plan.
- Judges: the two qualitative passes and the reconciliation ran on the opus class; both advocates ran on the sonnet class, so the judge class differs from every debater.

## Quantitative Scoring (50% weight)

Computed by `/tmp/ic-1099-quant2.py` (stdlib only, deterministic; the printout is in `quant-scores.log`, the numbers in `quant-scores.json`). The source requirements are the six acceptance ids of issue 1099.

| Metric | Weight | reviewer-1-card | reviewer-2-card | How it was computed |
|--------|--------|-----------------|-----------------|---------------------|
| Requirement coverage (RC) | 0.30 | 0.6667 (4 of 6) | 0.8333 (5 of 6) | A requirement id counts when it appears anywhere in the card (V1: REQ-1099002, 003, 004, 006; V2: 001, 002, 003, 004, 006) |
| Internal consistency (IC) | 0.25 | 1.0000 (0 of 46) | 1.0000 (0 of 31) | 1 minus contradictions between claims inside the same card; none found (V1's summary-count mismatch and V2's header-versus-self-report mismatch were graded under CORR-4) |
| Specificity ratio (SR) | 0.15 | 1.0000 (38 concrete, 0 vague) | 1.0000 (21 concrete, 0 vague) | Concrete statements over concrete plus vague ones |
| Dependency completeness (DC) | 0.15 | 1.0000 (1 of 1) | 1.0000 (no internal reference) | Bare `F<number>` references in the summary resolve to a finding of the same card; an empty set loses nothing |
| Section coverage (SC) | 0.15 | 1.0000 (2 of 2) | 1.0000 (2 of 2) | Level-2 sections over the maximum of both cards |
| **quant_score** | | **0.9000** | **0.9500** | 0.30 RC + 0.25 IC + 0.15 SR + 0.15 DC + 0.15 SC |

Limits of this layer: it measures presence and form, not whether a finding is true; RC rewards a card for naming more requirement ids.

## Qualitative Scoring (50% weight) and Position-Bias Mitigation

Two independent full evaluations of all 30 criteria for both cards: pass 1 in input order, pass 2 in reverse order. Both evaluators were given the same instruction: apply a criterion to a reviewer card by its nearest equivalent (risks are the risks of the reviewed plan the card names, mitigation is the fix or check it asks for), a criterion with no equivalent is NOT MET, and the facts the debate established count for CORR-1, CORR-2 and CORR-5.

| Criterion | Variant | Pass 1 | Pass 2 | Agreement | Final |
|-----------|---------|--------|--------|-----------|-------|
| RISK-4 | reviewer-1-card | MET | NOT MET | disagree | MET |
| COMP-1 | reviewer-2-card | NOT MET | MET | disagree | MET |
| CORR-2 | reviewer-2-card | NOT MET | MET | disagree | MET |
| CORR-5 | reviewer-2-card | NOT MET | MET | disagree | MET |
| RISK-4 | reviewer-2-card | MET | NOT MET | disagree | NOT MET |
| all other 55 criterion and card pairs | both | same | same | agree | as passed |

- Disagreements found: 5 of 60 criterion and card pairs, each re-evaluated with both pieces of evidence by a third evaluation whose verdict is final.
- The re-evaluation confirmed pass 1 once (reviewer-1-card RISK-4) and pass 2 four times.
- The generated block below carries every one of the 30 criteria for both cards with the final claim, evidence and verdict; it is the only place where the scoring cells are written.

<!-- BEGIN VALIDATED SCORING -->
## Validated qualitative scoring

### Completeness (5 criteria)

| Criterion | Meaning | reviewer-1-card verdict | reviewer-1-card claim | reviewer-1-card evidence | reviewer-2-card verdict | reviewer-2-card claim | reviewer-2-card evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| COMP-1 | Covers all explicit requirements from source input | NOT MET | The card covers every explicit requirement of the review task: auditing the whole plan against the spec for correctness, coverage and deviation classification. | Summary 'Not confirmed': 'I did not verify F-07, F-08, F-09, F-11, F-12 or F-13.' Debate R1 V1 advocate concedes V1 'missed C-011' and 'C-006, C-008, C-009 and C-010'. invariant-probe.md also lists plan defects 'both cards missed'. | MET | The card does the review task's explicit parts: it audits the plan's tasks against the spec and gives each Tier 1 finding from F-01 to F-13 a disposition. | Summary: "I audited all 16 tasks against the specification, Revision 1, the issue acceptance items and the coverage matrix." The Tier 1 list confirms F-01, F-03, F-05 and F-10, refines F-02, F-04, F-08 and F-13, and does not confirm F-06, F-07, F-09, F-11 and F-12. The missing clock finding (C-005) was a dropped finding inside the F-02 refinement, not a skipped requirement. |
| COMP-2 | Addresses edge cases and failure scenarios | MET | The card deals with edge cases and failure scenarios in the reviewed plan. | F-04: 'A None progress row has no key to sort by.' F3: 'Which rule wins when the sweep is skewed but progress is within 30 s is unstated.' F1: the over-budget fixture 'drops every progress row first'. | MET | The card deals with edge cases and failure scenarios in the reviewed plan. | F7: 'A reader ignoring generatedAt or resetting age on rollback passes the listed checks.' F9: 'Add a fixture containing idle worktrees.' F5: 'check two unread worktrees remain distinct'. |
| COMP-3 | Includes dependencies and prerequisites | MET | The card names dependencies and prerequisites between plan tasks. | F6: 'Task 8's allow-list names brainstorm reads that Task 10 adds, and Task 10's AC uses Task 8's wrapped-open test while depending only on Task 7.' It cites plan line 171 'Depends on: Task 7'. | MET | The card names dependencies and prerequisites between plan tasks. | F4: 'That type is introduced only in Task 4, which depends on Task 3. Introduce the result type before its first use'. |
| COMP-4 | Defines success/completion criteria | MET | The card states a verdict and what would make the plan pass. | Summary: 'Verdict: needs edits before /sc:implement. There are 2 blocking defects'. F-01: 'the fix is either to reorder the fit steps or to reword the acceptance line.' | MET | The card states a verdict and what would make the plan pass. | 'Verdict: FAIL... I found nine blocking problems and two non-blocking notes.' Each finding states a required change, e.g. F2: 'The check must explicitly permit the required package-list change.' |
| COMP-5 | Specifies what is explicitly out of scope | MET | The card says outright what it left out of its review. | 'Not confirmed: I did not verify F-07... I did not verify the 109 callers figure. I ran no tests and did not diff the golden files.' Closing line: 'Not checked: any test run, the golden files...' | MET | The card says outright what it left out of its review. | 'I did not run tests, render screens, measure a sweep, verify host scheduling, or independently measure package-entry sizes... No files were changed.' |
| Subtotal |  | 4/5 |  |  | 5/5 |  |  |

### Correctness (5 criteria)

| Criterion | Meaning | reviewer-1-card verdict | reviewer-1-card claim | reviewer-1-card evidence | reviewer-2-card verdict | reviewer-2-card claim | reviewer-2-card evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| CORR-1 | No factual errors or hallucinated claims | NOT MET | The card makes no claim the debate found false or unsupported. | Debate R2 V1 advocate: 'V1's "reorder" option was unavailable, and "owner-level choice" was overstated.' R1: 'The card also asserts "the wrapped-open allow-list is new" while its own summary says it did not verify that... V1 did not prove it.' | MET | The card makes no claim the debate found false or unsupported. | The debate regraded V2 findings but found none false. R2 V2 advocate: 'No finding on my card is invalid. F9's citation of source.md:227 is a pointer... the finding stands on merged-requirements.md:275.' The V1 advocate disputes grades, not facts. |
| CORR-2 | Technical approaches are feasible with stated constraints | NOT MET | The fixes the card proposes are workable within the spec's constraints. | The F-01 fix menu includes 'reorder the fit steps'. Debate R1 V2 advocate: 'Variant 1's "reorder the fit steps" option would contradict Revision 1'. R2 V1 advocate: 'That is not available. source.md:205 and Revision 1 D-002 (source.md:401) fix the order'. | MET | The fixes the card proposes can be done within the spec's limits, and the debate accepts the same routes. | F1: "The size-check fix must respect the specification's drop-progress-first order." F4: "Introduce the result type before its first use", which the debate calls "the obvious move". F8: "Attach it to the rendering task rather than adding a verification-only task", which matches the debate: "Carry it only as a bullet of Task 15, never as a task." Over-grading is a severity question, not a question of whether the fixes can be done. |
| CORR-3 | Terminology used consistently and accurately throughout | NOT MET | The card uses its labels and IDs consistently. | The summary uses Tier 1 IDs (F-01, F-03, F-10, F-02...). The findings block renumbers the same items F1, F2, F7, F3 with no mapping, so the summary's 'F-10' is the block's 'F7'. | NOT MET | The card uses its labels and IDs consistently. | The summary's 'stale-help gap (F-10)' is block F11, while block F10 is the coverage-matrix finding. Tier 1 IDs and the card's own IDs collide without a mapping. |
| CORR-4 | No internal contradictions (cross-validated with quantitative IC metric) | NOT MET | The card does not contradict itself. | The summary says '2 blocking defects and 4 non-blocking ones'. The findings block has 5 non-blocking items (F3, F4, F5, F6, F7), and the summary itself lists F-02, F-04, F-05, F-06 plus F-10 as a minor one. | NOT MET | The card does not contradict itself. | The header says 'model: claude-haiku-5-5' but 'reviewer_model_self_report: OpenAI ChatGPT'. The debate also notes the 'F8 internal tension': final runs 'belong to the executor', yet a live check is demanded. |
| CORR-5 | Claims supported by evidence or rationale within the document | NOT MET | Every claim in the card rests on evidence or reasoning shown in the card. | F6 claims 'The wrapped-open allow-list is new, not an existing guard', but the summary says 'I did not verify that the existing sweep tests hold no file-read allow-list'. The debate found this unproven (R1 V1 advocate concessions). | MET | Each finding is backed by plan and spec line citations and a stated reason. The debate disputes some severity grades, but that is about accuracy, not missing support. | F1 shows its arithmetic: "about 2,021,000 bytes, above the 1,835,008-byte budget". F3 cites plan line 69 against source.md:188. F4 gives its reason: "That type is introduced only in Task 4, which depends on Task 3." Tier 1 rejections give reasons: "Listing future allowed reads does not require those reads to exist yet." The debate's "over-graded" concessions dispute grades, not support. |
| Subtotal |  | 0/5 |  |  | 3/5 |  |  |

### Structure (5 criteria)

| Criterion | Meaning | reviewer-1-card verdict | reviewer-1-card claim | reviewer-1-card evidence | reviewer-2-card verdict | reviewer-2-card claim | reviewer-2-card evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| STR-1 | Logical section ordering (prerequisites before dependents) | MET | Sections come in a logical order. | Order: '## Summary' (verdict, confirmed, non-blocking, not confirmed), then '## Findings block', then the self-report and 'Not checked'. | MET | Sections come in a logical order. | Order: '## Summary' (verdict, reviewed paths, Tier 1 dispositions, additional findings, limits), then '## Findings block', then the self-report. |
| STR-2 | Consistent hierarchy depth (no orphaned subsections) | MET | Heading levels are consistent and no subsection is orphaned. | Two '##' sections (Summary, Findings block). The bold sub-labels 'Confirmed (own reads)', 'Confirmed, graded non-blocking' and 'Not confirmed' sit at one level under Summary. | MET | Heading levels are consistent and no subsection is orphaned. | Two '##' sections (Summary, Findings block); the Tier 1 dispositions are one flat bullet list under Summary. |
| STR-3 | Clear separation of concerns between sections | MET | Each section has its own job. | Summary holds the verdict and prose reasoning; the 'findings-v2' block holds the machine-readable findings with citations; the closing lines hold the self-report and scope limits. | MET | Each section has its own job. | Summary gives the verdict and the Tier 1 dispositions; the 'findings-v2' block holds the eleven findings with citations; the self-report stands apart. |
| STR-4 | Navigation aids present (table of contents, cross-references, or index) | MET | The card has navigation aids such as cross-references. | Cross-references throughout: 'plan line 97', 'plan line 162', 'source.md:188', 'commands.py:530', and citation objects with line_start/line_end in the findings block. | MET | The card has navigation aids such as cross-references. | Full absolute paths to the plan and spec in the Summary; citations with line ranges, e.g. 'line_start':156,'line_end':161 and source.md 401. |
| STR-5 | Follows conventions of the artifact type | MET | The card follows the reviewer-card conventions. | Header fields 'persona: analyzer', 'model_class', 'model_observed'; a fenced 'findings-v2' block with id/severity/blocking/category/citations; and a 'reviewer_model_self_report' line. | MET | The card follows the reviewer-card conventions. | Header fields 'persona: qa', 'model_class', 'model_observed'; a fenced 'findings-v2' block with id/severity/blocking/category/citations; a 'reviewer_model_self_report' line. |
| Subtotal |  | 5/5 |  |  | 5/5 |  |  |

### Clarity (5 criteria)

| Criterion | Meaning | reviewer-1-card verdict | reviewer-1-card claim | reviewer-1-card evidence | reviewer-2-card verdict | reviewer-2-card claim | reviewer-2-card evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| CLR-1 | Unambiguous language (no "should consider", "might", "as appropriate") | MET | The card avoids hedging words such as 'should consider', 'might' or 'as appropriate'. | Findings are flat statements: 'cannot pass', 'So the phase is blocked', 'The plan never defines running'. No 'should consider', 'might' or 'as appropriate' appears. | MET | The card avoids hedging words such as 'should consider', 'might' or 'as appropriate'. | Claims are direct: 'The retained-row acceptance check cannot pass.', 'so the expected phase is wrong', 'Add a fixture containing idle worktrees.' No hedge phrases found. |
| CLR-2 | Concrete rather than abstract (specific actions, not general principles) | MET | The card is concrete: specific numbers, lines and actions. | F-01: '100 worktrees x 235 package entries x about 86 bytes, which is about 2,021,000 bytes. The budget is 1.75 MiB, which is 1,835,008 bytes.' | MET | The card is concrete: specific numbers, lines and actions. | F1: 'package entries alone total about 2,021,000 bytes, above the 1,835,008-byte budget.' F9: 'Add a fixture containing idle worktrees.' |
| CLR-3 | Each section has a clear purpose statement or can be summarized in one sentence | MET | Each section can be summed up in one sentence. | Summary opens with 'Verdict: needs edits before /sc:implement.' and each bold sub-label states its group (confirmed, non-blocking, not confirmed). | MET | Each section can be summed up in one sentence. | Summary opens 'Verdict: FAIL... nine blocking problems and two non-blocking notes'; each finding opens with a grade label such as 'Blocking (Decision):'. |
| CLR-4 | Acronyms and domain terms defined on first use | NOT MET | Acronyms and domain terms are defined on first use. | 'AC', 'MiB', 'rest_bytes', 'fit_budget', 'Tier 1' and 'Revision 1' are used without definition (Summary; F4, F6 claims). | NOT MET | Acronyms and domain terms are defined on first use. | It defines some terms ('PackageFacts, the package result type'), but 'Tier 1', 'Revision 1', 'generatedAt', 'packages_omitted' and 'Known' (before F9) are used without definition. |
| CLR-5 | Actionable next steps or decision points clearly identified | MET | The card names clear next steps or decision points. | 'Verdict: needs edits before /sc:implement.' F-01: 'the fix is either to reorder the fit steps or to reword the acceptance line.' Closing: 'the F1 fix ... is an owner-level choice'. | MET | The card names clear next steps or decision points. | Grade labels 'Blocking (Decision)' and 'Blocking (Missing)' mark decision points. F8: 'Attach it to the rendering task rather than adding a verification-only task.' F11: 'Include the help text in the wording correction'. |
| Subtotal |  | 4/5 |  |  | 4/5 |  |  |

### Risk Coverage (5 criteria)

| Criterion | Meaning | reviewer-1-card verdict | reviewer-1-card claim | reviewer-1-card evidence | reviewer-2-card verdict | reviewer-2-card claim | reviewer-2-card evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| RISK-1 | Identifies at least 3 risks with probability and impact assessment | NOT MET | The card names at least 3 plan risks, each with a probability and an impact. | No evidence found - searched the Summary and findings block. There are severity and blocking flags (impact) but no likelihood estimate for any finding. | NOT MET | The card names at least 3 plan risks, each with a probability and an impact. | No evidence found - searched the Summary and findings F1-F11. There are severity and blocking grades (impact) but no likelihood estimate. |
| RISK-2 | Provides mitigation strategy for each identified risk | NOT MET | The card gives a fix for every risk it names. | Only F-01 has a fix ('reorder the fit steps or reword the acceptance line'). F2, F3, F4 and F5 name defects but give no repair. | NOT MET | The card gives a fix for every risk it names. | F1 gives no concrete repair (debate R1: 'F1 gives no repair... It never says what to change'; R2 V2 concession 'My F1 ... gave no repair'). F6 states the defect but no fix. |
| RISK-3 | Addresses failure modes and recovery procedures | MET | The card describes failure modes and how to recover from them. | F-01: Task 9's check 'cannot pass', with the recovery 'reorder the fit steps or ... reword the acceptance line'. Closing: 'The main risk is that the F1 fix ... is an owner-level choice'. | MET | The card describes failure modes and how to recover from them. | F7 failure mode: 'A reader ignoring generatedAt or resetting age on rollback passes the listed checks.' F4 recovery: 'Introduce the result type before its first use'. |
| RISK-4 | Considers external dependencies and their failure scenarios | MET | The card names a dependency the plan has on existing code outside the plan and says how it fails: the function Task 11 relies on has no clock. | Card F-02: "`parse_sweep(data, file_name)` has no clock (`sweepfile.py:268`)... The existing 1.0 second skew rule is in `view.py:540-542`, where `build_view` has a clock. Task 11 puts the 30 second rule 'here' without saying where the clock comes from." The debate confirms it: "Its one unique finding, the clock location (C-005), is correct. I checked `sweepfile.py`... no `now` or `clock` anywhere in the file." | NOT MET | The card does not look at any dependency outside the plan and how it could fail: it dismisses the brainstorm-file dependency without a failure analysis and leaves host scheduling unchecked. | The only mentions are a dismissal, "Do not confirm ... runtime dependency on the brainstorm file (F-12)", and a limit: "I did not ... verify host scheduling". F4's ordering problem ("introduced only in Task 4, which depends on Task 3") is inside the plan. F8 does not mention that a live check depends on the Orca runtime, a point only the debate raises: "UNVERIFIED: whether the observer can start without a live Orca runtime." |
| RISK-5 | Includes monitoring or validation mechanism for risk detection | NOT MET | The card proposes a check or monitor to detect the risks. | No evidence found - searched the Summary, findings F1-F7 and 'Not checked'. The card asks for no new test or validation step; F7 only notes that the existing AC misses the help text. | MET | The card proposes a check or monitor to detect the risks. | F5: 'check two unread worktrees remain distinct'. F9: 'Add a fixture containing idle worktrees'. F8: a 'live screen check against known fixture counts'. |
| Subtotal |  | 2/5 |  |  | 2/5 |  |  |

### Invariant & Edge Case Coverage (5 criteria)

| Criterion | Meaning | reviewer-1-card verdict | reviewer-1-card claim | reviewer-1-card evidence | reviewer-2-card verdict | reviewer-2-card claim | reviewer-2-card evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| INV-1 | Addresses boundary conditions for collections (empty, single-element, maximum size) | MET | The card looks at collection limits (empty, single, maximum size). | F1: at the maximum fixture (100 worktrees x 235 entries) 'fit_budget drops every progress row'. F4: 'a worktree with progress None has no key'. | MET | The card looks at collection limits (empty, single, maximum size). | F1: at the 100-worktree maximum fixture, 'Task 5 therefore drops every progress row'. F5: unknown rows when 'progress facts ... may be None'. |
| INV-2 | Handles state variable interactions across component boundaries | MET | The card looks at state passed between components. | F3: the 30 s rule is put in parse_sweep (sweepfile.py), but 'the clock lives in build_view next to the 1 s skew rule' (view.py), and the precedence between the two rules is unstated. | MET | The card looks at state passed between components. | F6: 'Task 13 exports only fields retained by the tolerant reader, which ignores unknown fields... A tolerated optional field would disappear from the snapshot', so reader state carries into the export. |
| INV-3 | Identifies guard condition gaps (missing validation, unguarded type assumptions) | MET | The card finds missing guards or unchecked assumptions. | F4: 'No task derives worktreeKey or label; unknown_worktree(reason) takes neither'. F3: which rule wins 'is unstated'. | MET | The card finds missing guards or unchecked assumptions. | F7: 'tests future observation time ... but not future publication time or retention of its age. A reader ignoring generatedAt ... passes the listed checks.' |
| INV-4 | Covers count divergence scenarios (off-by-one, inclusive/exclusive ranges) | MET | The card finds count or range disagreements. | F1: 'about 2,021,000 B exceeds the 1.75 MiB budget (1,835,008 B) in rest_bytes alone'. | MET | The card finds count or range disagreements. | F9: 'Task 13 defines Known as known worktrees over discovered worktrees. The requirements define measurable active worktrees over active plus unknown worktrees.' F1: 2,021,000 vs 1,835,008 bytes. |
| INV-5 | Considers interaction effects when features or components combine | MET | The card finds problems that come from tasks interacting. | F1: Task 5's 'drops every row' collides with Task 9's 'keeps progress rows for the first worktrees'. F6: Task 10 uses Task 8's test but depends only on Task 7. | MET | The card finds problems that come from tasks interacting. | F4: Task 3 needs PackageFacts, which is 'introduced only in Task 4, which depends on Task 3'. F2: Task 9's step-2 emptying conflicts with its own 'only progress and packages_omitted differ' check. |
| Subtotal |  | 5/5 |  |  | 5/5 |  |  |

### Qualitative summary and combined scores

| Candidate | Total MET | Denominator | Qualitative | Quantitative | Combined |
| --- | --- | --- | --- | --- | --- |
| reviewer-1-card | 20 | 30 | 0.66666666666666663 | 0.90000000000000002 | 0.78333333333333333 |
| reviewer-2-card | 24 | 30 | 0.80000000000000004 | 0.95000000000000007 | 0.875 |

### Edge Case Floor Check

| Candidate | Invariant subtotal | Eligible |
| --- | --- | --- |
| reviewer-1-card | 5/5 | true |
| reviewer-2-card | 5/5 | true |

Floor suspended: false
Floor warning: None

### Selected base

reviewer-2-card
<!-- END VALIDATED SCORING -->

## Margin analysis and tiebreaker

| | reviewer-1-card | reviewer-2-card |
|---|---|---|
| quant_score (weight 0.50) | 0.9000 | 0.9500 |
| qual_score (weight 0.50), final MET count over 30 | 0.6667 (20) | 0.8000 (24) |
| combined variant_score | 0.7833 | 0.8750 |

- Margin 0.0917, above the 0.05 tiebreaker trigger: no tiebreaker is needed. (For the record, the points on which both advocates named the same winner label split 4 to 4.)
- The qualitative layer decides: reviewer-2-card scores 24 against 20 mainly on Correctness (3 against 0) and Completeness (5 against 4). The debate showed reviewer-2-card's findings true and over-graded in four places, while reviewer-1-card's fix menu contained an option the spec forbids and several claims it left unverified.

## Selected Base: Variant 2 (reviewer-2-card, qa)

### Selection rationale

- reviewer-2-card found the larger set of real defects (the Task 9 wording contradiction C-008, the Known denominator C-011, the export gap C-004, the reader-time tests C-006, the missing identity inputs C-003, the ordering of `PackageFacts` C-009) with plan and spec citations that both advocates re-read; reviewer-1-card found two defects the other missed (the clock rule placed where no clock exists, C-005; the Task 8 and Task 10 order, C-012).
- Both cards agree on the two defects that are unpassable on their face (C-001, C-002).
- The base is not complete or well graded: it marked nine findings blocking where the rule gives five, offered no repair for its first finding, and its header names a Claude model while the reviewer reported being another model (an identity mismatch kept in the contract). The refactor plan regrades by the rule and adds the missing items.
- The eligibility floor (at least 1 of 5 on the invariant dimension) is met by both (5 of 5 each); no suspension applies.

### Strengths to preserve (from the base)

- A finding per defect with a grade word at the head of its claim and a stated required change.
- Line citations into plan and spec for every finding, and the arithmetic of the size check.
- Explicit dispositions for the Tier 1 findings, including those it did not confirm and why.

### Strengths to incorporate (from the non-base variant)

- C-005: the 30 second clock rule sits in `parse_sweep`, which has no clock; the cache hazard (Medium).
- C-007: the `--sweep-max-age` help string (Note).
- C-012: the Task 8 and Task 10 order (Note).
- The suggestion that no verification-only task is needed (agrees with the debate on C-010).
- Regrade by the rule: five blocking findings from the cards (C-001, C-002, C-004, C-008, C-011), the rest Medium or Note, plus the two probe findings the orchestrator checked.
