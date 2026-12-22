# Base Selection: reviewer cards for the plan of issue 821 W13

Variants: variant-1 = reviewer 1 (haiku class, analyzer lens, calibrated 0.83); variant-2 = reviewer 2 (opus class, qa lens, calibrated 0.76). Candidate ids were saved in `candidate-inputs.json` before evaluation.

## Quantitative Scoring (50% weight)

Details and manual inputs: `quant-scores.md`. The counts come from a script (`/tmp/w13_quant_cards.py`, a copy of the brainstorm run's counter); RC is manual (11 review-scope items), and the counter's first run gave DC 0.0000 because it treated references to the spec and the issue criteria as internal; those are other-document references and are excluded (disclosed in `quant-scores.md`).

| Metric | Weight | variant-1 | variant-2 |
|--------|--------|-----------|-----------|
| RC requirement coverage | 0.30 | 0.7273 (8 of 11) | 0.8182 (9 of 11) |
| IC internal consistency | 0.25 | 1.0000 | 1.0000 |
| SR specificity ratio | 0.15 | 1.0000 | 1.0000 |
| DC dependency completeness | 0.15 | 1.0000 | 1.0000 |
| SC section coverage | 0.15 | 1.0000 | 1.0000 |
| quant_score | | 0.9182 | 0.9455 |

## Qualitative Scoring (50% weight) - Additive Binary Rubric

Two independent evaluator passes (pass 1 in order variant-1, variant-2; pass 2 in reverse order) scored all 30 criteria for both variants (`qual-pass-1.json`, `qual-pass-2.json`). The passes disagreed on 5 criterion-variant pairs (variant-1: COMP-1, CLR-4, RISK-1, INV-1; variant-2: COMP-4); each was re-evaluated with both pieces of evidence in `reconciliation.json` (final verdicts: variant-1 COMP-1 NOT MET, CLR-4 NOT MET, RISK-1 NOT MET, INV-1 MET; variant-2 COMP-4 MET). One disclosed wording repair: pass 2 had written "No evidence found of a contradiction" as the evidence of MET verdicts for CORR-4 (both variants) and CLR-1 (variant-1); the validator rejects that phrase for MET, so the sentence was reworded to "Searched ... found no contradiction"; the verdicts did not change. The rubric is written for documents; the evaluators applied it to review cards by analogy.

<!-- BEGIN VALIDATED SCORING -->
## Validated qualitative scoring

### Completeness (5 criteria)

| Criterion | Meaning | variant-1 verdict | variant-1 claim | variant-1 evidence | variant-2 verdict | variant-2 claim | variant-2 evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| COMP-1 | Covers all explicit requirements from source input | NOT MET | Covers all explicit requirements from source input is not met in variant-1 after re-evaluating both passes | NOT MET. Pass 2 credits the ruling on all nine Tier 1 findings, which is real (card section 'Disagreements with the Tier 1 card'). But the review scope in the reviewer brief also required checking the plan's acceptance lines against the spec's delivery rules and the test list against the spec test table; the card never checks Task 8's acceptance lines against the exactly-one-line issue rule (diff point U-001) or the second named follow-up (U-002), both confirmed real by both advocates (debate-transcript, Round 2), and it never audits the coverage matrix against the spec body. Searched: Findings, Checked and sound, Disagreements. | NOT MET | Covers all explicit requirements from source input is not met in variant-2 | No evidence found - searched Findings, Checked and sound, Disagreements. It is silent on Tier 1 F-05, F-06, F-07 and F-08 (it rules on only five of nine), and it did not check docs/designs/issue-watcher.md beyond lines 488-509 and 903-905. |
| COMP-2 | Addresses edge cases and failure scenarios | MET | Addresses edge cases and failure scenarios is met in variant-1 | Checked and sound: 'Discovery failure and a successful empty discovery read remain distinct'; 'clock-rollback' and 'retry-count' checks; F-02 analysis of the failed-save path ('raise OSError("state_dir_unwritable")'). | MET | Addresses edge cases and failure scenarios is met in variant-2 | R2-F5 failed-save path ('_conclude writes no lines at all, because it raises before appending'); R2-F9 patch must raise OSError; R2-F10 mixed-store size limit. |
| COMP-3 | Includes dependencies and prerequisites | MET | Includes dependencies and prerequisites is met in variant-1 | Checked and sound: 'Its dependencies create the trimming functions and register the warning before the caller uses them' and 'eligibility prerequisites' were read. | MET | Includes dependencies and prerequisites is met in variant-2 | R2-F1: 'Both targets exist in the Makefile (lint: runs ruff check ., test: runs uv run pytest)'; sound list: 'Every test file named in a run command exists' and helpers exist at stated lines. |
| COMP-4 | Defines success/completion criteria | MET | Defines success/completion criteria is met in variant-1 | R1-F2: 'Completing all eight tasks therefore does not establish the required acceptance outcome', naming the combined suites, lint, full suite and clean-baseline comparison; header 'verdict: FAIL'. | MET | Defines success/completion criteria is met in variant-2 after re-evaluating both passes | MET. R2-F1 names the completion gate of the plan in full ('uv run pytest tests/issue_watch tests/issue_pipeline -v', 'make lint', 'make test', and the rule that a remaining failure is shown to fail identically on a clean origin/integration) and says what is wrong if it is absent ('the plan can be marked done with failing new tests or a ruff error'). Pass 2 required an overall pass/fail verdict inside the card; the criterion as applied to a review asks whether completion criteria are defined, and this card defines them for the plan under review. |
| COMP-5 | Specifies what is explicitly out of scope | MET | Specifies what is explicitly out of scope is met in variant-1 | 'No files changed and no commands or tests ran. This is a pre-execution review; runtime acceptance remains unverified.' Also R1-F3 says the card does not ask to implement the excluded W14/W15 features. | MET | Specifies what is explicitly out of scope is met in variant-2 | 'I did not check docs/designs/issue-watcher.md beyond lines 488-509 and 903-905, and I ran no code. R2-F10 rests on a hand count of bytes per entry.' |
| Subtotal |  | 4/5 |  |  | 4/5 |  |  |

### Correctness (5 criteria)

| Criterion | Meaning | variant-1 verdict | variant-1 claim | variant-1 evidence | variant-2 verdict | variant-2 claim | variant-2 evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| CORR-1 | No factual errors or hallucinated claims | NOT MET | No factual errors or hallucinated claims is not met in variant-1 | F-09 rejection cites dispatch.py:236 'e.pending_at is not None' as the in-flight counting condition; the debate established that line belongs to _opened_this_sweep and no in-flight cap exists. R1-F3 also calls the Covers tag a coverage-label error although the debate showed quality-gates.md requires it. | NOT MET | No factual errors or hallucinated claims is not met in variant-2 | R2-F9 anchors FailingStore at test_cycle.py:5930 (actually tests/issue_watch/conftest.py:194); R2-F6 says nothing depends on the Covers tag although quality-gates.md:30 requires it; the SPEC line numbers are 43 past the real source.md lines. |
| CORR-2 | Technical approaches are feasible with stated constraints | MET | Technical approaches are feasible with stated constraints is met in variant-1 | R1-F1 remedy: 'Assign the pruning result to local doc before trimming, or pass the already-pruned self.doc', grounded in cycle.py:2164 'self.doc = record.prune_consumed_log(doc, now)'; feasible with existing code. | MET | Technical approaches are feasible with stated constraints is met in variant-2 | R2-F5 'unless it names res.lines' (cycle.py:2235 lines=lines); R2-F9 patch target superclaude.cli.swarm.atomic with OSError, grounded in record.py:450 lazy import. |
| CORR-3 | Terminology used consistently and accurately throughout | MET | Terminology used consistently and accurately throughout is met in variant-1 | Grade labels 'Blocking (Decision)', 'Blocking (Missing)', 'Note' are used consistently; Tier 1 ids F-01..F-09 are mapped to R1-F ids ('recorded above as R1-F2'). | MET | Terminology used consistently and accurately throughout is met in variant-2 | Grades Blocking (Missing), Blocking (Decision), Medium, Note are used consistently, and PLAN and SPEC are defined once in the header line. |
| CORR-4 | No internal contradictions (cross-validated with quantitative IC metric) | MET | No internal contradictions is met in variant-1 | No contradiction found across Findings, Checked and sound and Disagreements; 'two blocking findings concern the proposed implementation ... not that current code has regressed' agrees with the finding text. | MET | No internal contradictions is met in variant-2 | No contradiction found; R2-F7 'nothing breaks now' agrees with its Medium grade, and the sound list does not conflict with R2-F8. |
| CORR-5 | Claims supported by evidence or rationale within the document | MET | Claims supported by evidence or rationale within the document is met in variant-1 | Each finding carries absolute-path citations with quotes, e.g. R1-F1 cites plan:73 'Call doc, removed, size = record.trim_store(doc, keep, now)', cycle.py:2164 and test_cycle.py:5001. | MET | Claims supported by evidence or rationale within the document is met in variant-2 | Every finding ends with quoted evidence, e.g. R2-F3: SPEC:244 'names issue 821 on exactly one line ... never Fixes'; PLAN:134 'holds the Refs line, the verbatim sentence and the three limits'. |
| Subtotal |  | 4/5 |  |  | 4/5 |  |  |

### Structure (5 criteria)

| Criterion | Meaning | variant-1 verdict | variant-1 claim | variant-1 evidence | variant-2 verdict | variant-2 claim | variant-2 evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| STR-1 | Logical section ordering (prerequisites before dependents) | MET | Logical section ordering is met in variant-1 | Header, Findings (ordered Blocking, Blocking, Note, Note), Checked and sound, Disagreements with Tier 1 card, Calibration. | MET | Logical section ordering is met in variant-2 | Findings ordered Blocking x4, Medium x3, Note x3; then Checked and sound, Disagreements, orchestrator note, Calibration. |
| STR-2 | Consistent hierarchy depth (no orphaned subsections) | MET | Consistent hierarchy depth is met in variant-1 | Flat structure: four ## sections with bullet items; no orphaned subsections. | MET | Consistent hierarchy depth is met in variant-2 | Flat ## sections with bullet items throughout; no orphaned subsections. |
| STR-3 | Clear separation of concerns between sections | MET | Clear separation of concerns between sections is met in variant-1 | New findings, verified-sound items and rulings on Tier 1 findings sit in separate headed sections. | MET | Clear separation of concerns between sections is met in variant-2 | Findings, Checked and sound, and Disagreements with the Tier 1 card are separate headed sections; each finding separates Affected action, If left, and evidence. |
| STR-4 | Navigation aids present (table of contents, cross-references, or index) | MET | Navigation aids present is met in variant-1 | Stable finding ids R1-F1..R1-F4 and explicit cross-references in Disagreements: 'regrade to Blocking (Missing), recorded above as R1-F2'. | MET | Navigation aids present is met in variant-2 | Stable ids R2-F1..R2-F10 and cross-reference in Disagreements: 'Tier 1 missed R2-F3 ... and R2-F4'; header defines PLAN and SPEC shorthand for citations. |
| STR-5 | Follows conventions of the artifact type | MET | Follows conventions of the artifact type is met in variant-1 | Reviewer-card header fields (reviewer, persona, model_class, self-report, verdict: FAIL), graded findings, Checked and sound, Disagreements with the Tier 1 card. | NOT MET | Follows conventions of the artifact type is not met in variant-2 | No evidence found - searched header. Unlike variant-1 it has no 'verdict:' header line, uses repo-relative paths, and cites SPEC lines in a numbering that does not match the spec file (needs an orchestrator note to correct). |
| Subtotal |  | 5/5 |  |  | 4/5 |  |  |

### Clarity (5 criteria)

| Criterion | Meaning | variant-1 verdict | variant-1 claim | variant-1 evidence | variant-2 verdict | variant-2 claim | variant-2 evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| CLR-1 | Unambiguous language (no "should consider", "might", "as appropriate") | MET | Unambiguous language is met in variant-1 | Findings and rulings are stated flatly: 'Following the proposed insertion literally restores expired log records on every saving cycle'; 'reject as a demonstrated defect'. No should-consider style hedging. | NOT MET | Unambiguous language is not met in variant-2 | R2-F10 'may be tight', 'may need its counts tuned'; R2-F9 'the first attempt may patch the wrong module'; 'probably' style hedges appear in the findings. |
| CLR-2 | Concrete rather than abstract (specific actions, not general principles) | MET | Concrete rather than abstract is met in variant-1 | R1-F1 names the exact assignment to change; R1-F2 names the required commands 'uv run pytest tests/issue_watch tests/issue_pipeline -v, then make lint and make test'. | MET | Concrete rather than abstract is met in variant-2 | R2-F9 names the patch target 'superclaude.cli.swarm.atomic' and exception 'OSError'; R2-F5 names 'res.lines'; R2-F10 'assert its own size after the trim'. |
| CLR-3 | Each section has a clear purpose statement or can be summarized in one sentence | MET | Each section has a clear purpose statement or can be summarized in one sentence is met in variant-1 | Section titles 'Findings', 'Checked and sound', 'Disagreements with the Tier 1 card' each summarize in one sentence; each finding opens with its grade and one-line defect. | MET | Each section has a clear purpose statement or can be summarized in one sentence is met in variant-2 | Each finding is a labeled one-line defect followed by Affected action; sections are titled Findings, Checked and sound, Disagreements with the Tier 1 card. |
| CLR-4 | Acronyms and domain terms defined on first use | NOT MET | Acronyms and domain terms defined on first use is not met in variant-1 after re-evaluating both passes | NOT MET. Pass 2 credits plain-words explanations in the prose, but the card uses 'Blocking (Decision)', 'Blocking (Missing)', 'Tier 1 card', 'F-01' to 'F-09', 'W14, W15' (inside a quote) and 'REQ-821002' without defining them anywhere in the card (searched Findings, Checked and sound, Disagreements); the reader needs the brief for the grading terms. | NOT MET | Acronyms and domain terms defined on first use is not met in variant-2 | No evidence found - searched Findings. 'consumer-unknown', 'T-15', 'FU-11', 'FR-020' and the 'Blocking (Decision)/(Missing)' labels are not defined, though W14 and W15 are glossed inline. |
| CLR-5 | Actionable next steps or decision points clearly identified | MET | Actionable next steps or decision points clearly identified is met in variant-1 | R1-F1 'Assign the pruning result to local doc before trimming'; R1-F2 'Add the final verification step after the new tests exist'; R1-F3 'Correcting the label'; overall 'verdict: FAIL'. | NOT MET | Actionable next steps or decision points clearly identified is not met in variant-2 | No evidence found - searched R2-F1, R2-F2, R2-F3. These Blocking findings give 'Affected action' and 'If left' but no corrective step (only R2-F4 'The fix is one sentence' and R2-F5 'unless it names res.lines' do), and there is no overall verdict. |
| Subtotal |  | 4/5 |  |  | 2/5 |  |  |

### Risk Coverage (5 criteria)

| Criterion | Meaning | variant-1 verdict | variant-1 claim | variant-1 evidence | variant-2 verdict | variant-2 claim | variant-2 evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| RISK-1 | Identifies at least 3 risks with probability and impact assessment | NOT MET | Identifies at least 3 risks with probability and impact assessment is not met in variant-1 after re-evaluating both passes | NOT MET. Only R1-F1 pairs a frequency with an impact ('restores expired log records on every saving cycle, even below the size limit' and 'breaks the existing pruning acceptance test'). R1-F2 states an impact without a probability ('does not establish the required acceptance outcome'); R1-F3 and R1-F4 state only 'changes no required product behaviour'. One finding with both parts is below the threshold of three. | MET | Identifies at least 3 risks with probability and impact assessment is met in variant-2 | Each finding has a severity and an 'If left' impact with condition, e.g. R2-F3 'a body that also contains Fixes #821 ... still passes ... a closing keyword could close issue 821'; R2-F2 'the Task 4 run fails, or a careless fix stops the 24-hour pruning'; R2-F10 flagged 'UNVERIFIED estimate'. |
| RISK-2 | Provides mitigation strategy for each identified risk | NOT MET | Provides mitigation strategy for each identified risk is not met in variant-1 | R1-F4 (punctuation mismatch) states no mitigation, and R1-F2 gives only 'Add the final verification step' without saying how within the plan format; mitigation is not given for each risk. | NOT MET | Provides mitigation strategy for each identified risk is not met in variant-2 | No evidence found - searched all findings. R2-F1, R2-F2, R2-F3, R2-F6, R2-F7 and R2-F8 name no mitigation. |
| RISK-3 | Addresses failure modes and recovery procedures | MET | Addresses failure modes and recovery procedures is met in variant-1 | R1-F1 states the failure mode (restores expired log records) and the repair; the F-02 analysis covers the failed-save path; the card also records its own failed lookup and recovery ('A filename search located the watcher's dispatcher'). | MET | Addresses failure modes and recovery procedures is met in variant-2 | R2-F5 failed-save path where the warning placement guards nothing; R2-F9 alternative 'The existing FailingStore is a ready alternative'; R2-F2 failure of Task 4's own check. |
| RISK-4 | Considers external dependencies and their failure scenarios | MET | Considers external dependencies and their failure scenarios is met in variant-1 | F-09 weighs the coordinator/dispatch reader's counting condition; the sound list notes 'coordinator-reader checks'; the source lookup failure at the assumed dispatch location is reported. | MET | Considers external dependencies and their failure scenarios is met in variant-2 | R2-F6 'consumer-unknown' (searched the implement protocol for a Covers: reader); R2-F7 a later in-flight cap; R2-F9 failed write raising OSError. |
| RISK-5 | Includes monitoring or validation mechanism for risk detection | MET | Includes monitoring or validation mechanism for risk detection is met in variant-1 | R1-F1 says the defect 'breaks the existing pruning acceptance test' (tests/issue_watch/test_cycle.py:5001); R1-F2 requires the full verification step with comparison to the clean baseline. | MET | Includes monitoring or validation mechanism for risk detection is met in variant-2 | R2-F1 requires combined pytest, make lint, make test; R2-F10 'The test should assert its own size after the trim'; R2-F5 'names res.lines'. |
| Subtotal |  | 3/5 |  |  | 4/5 |  |  |

### Invariant & Edge Case Coverage (5 criteria)

| Criterion | Meaning | variant-1 verdict | variant-1 claim | variant-1 evidence | variant-2 verdict | variant-2 claim | variant-2 evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| INV-1 | Addresses boundary conditions for collections (empty, single-element, maximum size) | MET | Addresses boundary conditions for collections (empty, single-element, maximum size) is met in variant-1 after re-evaluating both passes | MET. 'Checked and sound': 'Discovery failure and a successful empty discovery read remain distinct' is an explicit empty-collection boundary check on the plan's trim guard, and the plan checks named there ('threshold, protected-entry') cover the size limit. Pass 2 required a dedicated size or single-element analysis; the criterion asks only that a boundary of a collection be addressed, and this one is addressed with a stated conclusion. | MET | Addresses boundary conditions for collections is met in variant-2 | R2-F10: 1,200 claimed entries plus 50 each of about nine protected kinds near the 1 MiB limit; 'result under the limit holds only with about five kinds'. |
| INV-2 | Handles state variable interactions across component boundaries | MET | Handles state variable interactions across component boundaries is met in variant-1 | R1-F1: the prune result goes to self.doc while the trim receives local doc, so Task 4 overwrites the pruned document; also the audit lines returned from the cycle (F-02). | MET | Handles state variable interactions across component boundaries is met in variant-2 | R2-F2: prune_consumed_log result goes into self.doc, trim_store(doc) takes the local doc, 'the pruned document is replaced by the unpruned one'; R2-F5 res.lines vs audit.jsonl. |
| INV-3 | Identifies guard condition gaps (missing validation, unguarded type assumptions) | NOT MET | Identifies guard condition gaps is not met in variant-1 | No evidence found - searched Findings and Checked and sound. It reports no missing validation or check that lets a wrong output pass; its F-02 ruling says the failed-save check can detect the error, and eligibility guards are only confirmed sound. | MET | Identifies guard condition gaps is met in variant-2 | R2-F3: Task 8 checks only 'holds the Refs line', so a body with Fixes #821 or two issue lines passes; R2-F5: 'The check passes with or without the after-save placement unless it names res.lines'. |
| INV-4 | Covers count divergence scenarios (off-by-one, inclusive/exclusive ranges) | NOT MET | Covers count divergence scenarios is not met in variant-1 | No evidence found - searched all sections. It never checks the 79-to-80 reason-count change, the pinned 79 name, or test-count tallies. | MET | Covers count divergence scenarios is met in variant-2 | R2-F8: after the count changes 79 to 80, 'test_reasons_pin_79_names__ac14_fr020_nfr006' still says 79; sound list: 'EXPECTED_NAMES holds 79 names ... the 79s are at lines 42, 259, 260 and 263'; 12 plus 12 test tallies. |
| INV-5 | Considers interaction effects when features or components combine | MET | Considers interaction effects when features or components combine is met in variant-1 | R1-F1 prune-then-trim interaction; 'Dry runs still take the separate shadow-save path. The warning is explicitly placed after the real save.' | MET | Considers interaction effects when features or components combine is met in variant-2 | R2-F7 trimmed failed entries vs a future in-flight cap ('pruning must not drop an entry that still counts'); R2-F2 prune-then-trim interaction. |
| Subtotal |  | 3/5 |  |  | 5/5 |  |  |

### Qualitative summary and combined scores

| Candidate | Total MET | Denominator | Qualitative | Quantitative | Combined |
| --- | --- | --- | --- | --- | --- |
| variant-1 | 23 | 30 | 0.76666666666666672 | 0.91820000000000002 | 0.84243333333333337 |
| variant-2 | 23 | 30 | 0.76666666666666672 | 0.94550000000000001 | 0.85608333333333331 |

### Edge Case Floor Check

| Candidate | Invariant subtotal | Eligible |
| --- | --- | --- |
| variant-1 | 3/5 | true |
| variant-2 | 5/5 | true |

Floor suspended: false
Floor warning: None

### Selected base

variant-1
<!-- END VALIDATED SCORING -->

## Position-Bias Mitigation

- Pass 1 order: variant-1, variant-2. Pass 2 order: variant-2, variant-1.
- Disagreements found: 5 of 60 criterion-variant pairs. Verdicts changed by re-evaluation relative to pass 2: 3 (variant-1 COMP-1, CLR-4, RISK-1 returned to NOT MET); relative to pass 1: 0.

## Combined Scoring

| Variant | quant (0.50) | qual (0.50) | combined |
|---------|--------------|-------------|----------|
| variant-1 | 0.9182 | 0.7667 (23 of 30) | 0.8424 |
| variant-2 | 0.9455 | 0.7667 (23 of 30) | 0.8561 |

Margin: 0.0137 (1.4 percent), below the 5 percent tiebreaker band. Both variants are eligible (invariant subtotals 3 of 5 and 5 of 5).

Tiebreaker level 1, debate performance (points won in the Step 2 scoring matrix, `debate-transcript.md`): variant-1 won 9 (S-002, C-001, C-002, C-003, C-004, C-005, X-002, U-004, U-005), variant-2 won 3 (U-001, U-002, U-003); X-001 and A-001 were split. Variant-1 wins the tiebreaker. Applied: level 1.

## Selected Base: variant-1 (reviewer 1, haiku class, analyzer lens)

Selection rationale: nearly equal scores (1.4 percent apart); variant-1 won the debate on 9 of the points that separated the cards, its rulings on the Tier 1 findings F-05 to F-09 held, and its calibrated score is higher (0.83 against 0.76). Its weaknesses, recorded for the merge: it missed the Task 8 acceptance-line gap (U-001) and the second follow-up (U-002), it graded the final-gate finding Blocking (later Medium by its own advocate), it graded Task 8's `Covers` line a Note (it is required by the workflow gate), and its rejection of the in-flight watch-out cites `dispatch.py:236`, which is the sweep check and not an in-flight cap (CORR-1 NOT MET).

Strengths to preserve: all nine Tier 1 findings ruled on; the Task 4 finding with a four-way citation; the clean "checked and sound" list.

Strengths to incorporate from variant-2: U-001 (Task 8 acceptance lines do not test the one-line rule or the banned words), U-002 (second follow-up not named), U-003 (test name keeps 79), X-001 (the failed-save check names no observable; Medium with `res.lines` as the fix), the SPEC line offset note, and the cure text for the gate finding (Constraints line plus run bullets, final run on Task 7).
