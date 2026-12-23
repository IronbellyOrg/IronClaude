# Base Selection (second review)

## Quantitative scoring (layer weight 0.50)

Computed by `quant.py` (output in `quant.json`). RC counts the 6 Tier 1 findings (F1 to F6) answered by a verdict row; IC found 0 contradictions in 15 claims per card; SR is concrete statements over concrete plus vague; DC is internal finding ids that resolve; SC is top-level sections over the maximum.

| Metric | Weight | Variant A (variant-1-original) | Variant B (variant-2-original) |
|--------|--------|--------------------------------|--------------------------------|
| RC requirement coverage | 0.30 | 1.000 | 1.000 |
| IC internal consistency | 0.25 | 1.000 | 1.000 |
| SR specificity ratio | 0.15 | 1.000 | 1.000 |
| DC dependency completeness | 0.15 | 1.000 | 1.000 |
| SC section coverage | 0.15 | 0.875 (7 of 8) | 1.000 (8 of 8) |
| quant_score | | 0.98125 | 1.00000 |

## Position-bias mitigation

Pass 1 scored A then B; pass 2 scored B then A (separate sonnet-class judges, files `scoring-pass-1.json` and `scoring-pass-2.json`). Disagreements: A CORR-1 (pass 1 MET, pass 2 NOT MET) and B STR-5 (pass 1 NOT MET, pass 2 MET). The orchestrator re-evaluated both with the evidence of both passes side by side: A CORR-1 is MET (every claim the advocates and the orchestrator opened held; the identity mismatch is metadata, not a factual error in a claim); B STR-5 is MET (the card parses with `yaml.safe_load`, 9 findings; the fix values with a colon are double-quoted). Both are in the reconciliation rows below. Nonfunctional note: the first pass wrote `NOT_MET`; the validator needs `NOT MET`, which was corrected mechanically in both files.

<!-- BEGIN VALIDATED SCORING -->
## Validated qualitative scoring

### Completeness (5 criteria)

| Criterion | Meaning | variant-1-original verdict | variant-1-original claim | variant-1-original evidence | variant-2-original verdict | variant-2-original claim | variant-2-original evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| COMP-1 | Covers all explicit requirements from source input | MET | Card has findings, all six F1..F6 verdict rows, a coverage_audit and the self-report field. | Findings R1-1..R1-9; t1_findings_verdicts lists F1..F6; coverage_audit has 8 entries; reviewer_model_self_report is present on line 4. | MET | Card has findings, all six F1..F6 verdict rows, a coverage_audit and the self-report field. | Findings R2-1..R2-9; t1_findings_verdicts lists F1..F6 (F2 regrade, F3 and F6 disagree); coverage_audit has 8 entries; reviewer_model_self_report is present. |
| COMP-2 | Addresses edge cases and failure scenarios | MET | Edge cases and failure scenarios are addressed. | R1-4 covers crash between raw spool and summary publication; R1-5 same output with different exit codes; R1-6 exit zero with failing output; F5 notes the no-input case. | MET | Edge cases and failure scenarios are addressed. | R2-1 crash/no repair path at the end commit; R2-3 crash leaving a partial summary; R2-5 whole-package to-do/done move of legacy raw logs; R2-8 CRLF versus lone CR. |
| COMP-3 | Includes dependencies and prerequisites | MET | Dependencies and prerequisites between tasks are identified. | R1-9 shows the red test is written in Task 13 after Tasks 2-6 and cites the S1 slice row; R1-3 ties Task 5 output to Task 12's comparison; R1-2 ties Task 8 to the handoff.py validator. | MET | Dependencies and prerequisites are included. | R2-6 uses 'Depends on: Task 12' (plan line 220) to show stage-plan has no evidence check until Task 13; R2-7 traces the template line count to qa.md; R2-2 traces Task 2's need for Task 1's number. |
| COMP-4 | Defines success/completion criteria | MET | Success and completion criteria are stated for fixes. | R1-1 fix redefines Task 18's completion rule as a work-tree --files check; R1-5 fix requires a same-output/different-exit-code conflict test; R1-8 requires one fixture test per summarizer. | MET | Success and completion criteria are defined. | Fixes rewrite acceptance lines: R2-1 'Change the acceptance line to match'; R2-6 add 'evidence check --files exits 0'; R2-9 reword the Task 1 acceptance line. |
| COMP-5 | Specifies what is explicitly out of scope | MET | Out-of-scope and unverified items are stated. | Last coverage_audit lines: 'No command, test, build, network request, or file mutation was performed' and 'Runtime limits, archive access, actual hook installation, and measured policy thresholds remain unverified.' | MET | Out-of-scope and unverified items are stated. | notes_from_reviewer: 'I did not run any command; I only read files' and the unconfirmed tracked status of review-input-T3-A2.md; coverage_audit marks the spec test names as PROPOSED (a Note). |
| Subtotal |  | 5/5 |  |  | 5/5 |  |  |

### Correctness (5 criteria)

| Criterion | Meaning | variant-1-original verdict | variant-1-original claim | variant-1-original evidence | variant-2-original verdict | variant-2-original claim | variant-2-original evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| CORR-1 | No factual errors or hallucinated claims | MET | CORR-1 is met in variant-1-original | Every claim and quote of card 1 that the two advocates, the calibrator and the orchestrator opened held: handoff.py:103 and :219 (R1-2), requirements lines 105, 118-119, 248-249, 278-279 and 309, qa.md:297. The self-report 'OpenAI ChatGPT' disagrees with the pinned model, which the orchestrator note records as identity_mismatch_suspected; that is a metadata observation about the reviewer, not a factual error in the card's claims, so the criterion is met. | MET | Findings are factually grounded in checked sources. | Requirements line 240 (FR-003 --keep-first), 278-279 (NFR-001/002 absent from the plan) and 308 (stop 'would not refuse the raw fixtures') are confirmed; the plan has no os.replace or temp-file wording, supporting R2-3. The tracked status of the 5,241-line file is explicitly flagged as an assumption. |
| CORR-2 | Technical approaches are feasible with stated constraints | MET | Proposed fixes are feasible within the plan's constraints. | Each fix is a bounded plan edit (e.g. R1-1 use --files and stop for the owner; R1-9 move the probe to Task 2 'without leaving the intermediate default suite failing'). | MET | Proposed fixes are feasible. | Fixes are small edits, e.g. R2-4 rename to range-check-pr.md; R2-1 run check --files over ./artifacts and list cited refusals for an owner stop. |
| CORR-3 | Terminology used consistently and accurately throughout | MET | Terminology is used consistently. | Every claim carries the 'Drift:' taxonomy label with a Blocking(Decision\|Missing) grade; 'cited-evidence', 'spool', 'summary' are used the same way throughout. | MET | Terminology is consistent. | Uses Blocking(Decision\|Missing), Medium and Note grades consistently; 'consumer-unknown' on R2-5 matches the F5 usage; 'cited-evidence', 'capture --from' are used uniformly. |
| CORR-4 | No internal contradictions (cross-validated with quantitative IC metric) | MET | No internal contradictions. | F3 'disagree, Note' is reconciled with R1-2: the evidence line says 'Its real blocker is the unchanged record validator, reported as R1-2'; F6 disagree matches R1-1 and R1-2. | MET | No internal contradictions. | F6 'verified clean claim does not hold' matches R2-1/R2-2; R2-1 and R2-4 about range-check.md do not conflict; F2 regrade to Note matches the explanation that the clash comes from the spec's Revision 1. |
| CORR-5 | Claims supported by evidence or rationale within the document | MET | Claims are supported with quoted citations. | Every finding has 3-4 citations with path, line range and quote, pairing a plan line with a source or requirements line (e.g. R1-5 lines 93/100 vs requirements line 249). | MET | Claims are supported with evidence. | Each finding quotes plan lines plus a spec or requirements line (e.g. R2-2 quotes plan line 45, requirements line 308, plan line 67 and the review-input file). |
| Subtotal |  | 5/5 |  |  | 5/5 |  |  |

### Structure (5 criteria)

| Criterion | Meaning | variant-1-original verdict | variant-1-original claim | variant-1-original evidence | variant-2-original verdict | variant-2-original claim | variant-2-original evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| STR-1 | Logical section ordering (prerequisites before dependents) | MET | Sections and findings follow a logical order. | Plan-internal conflicts (R1-1..R1-3) come before omissions found outside the card (R1-4..R1-9); the file order is findings, verdicts, then coverage_audit. Grades are not sorted by severity, but all are Blocking. | MET | Findings are ordered logically. | Ordered by severity: R2-1..R2-3 Blocking, R2-4..R2-7 Medium, R2-8..R2-9 Note; then verdicts, then coverage_audit. |
| STR-2 | Consistent hierarchy depth (no orphaned subsections) | MET | Hierarchy depth is consistent. | All nine findings use the same keys (id, grade, claim, citations, affected_action, fix); verdict rows and audit entries are one level each. | MET | Hierarchy depth is consistent. | All nine findings use identical keys (id, grade, claim, citations, affected_action, fix); verdict rows are flat. |
| STR-3 | Clear separation of concerns between sections | MET | Concerns are separated between sections. | findings holds defects, t1_findings_verdicts holds per-F verdicts, coverage_audit holds scope and verification notes; coverage_audit entries only point back to R1-x ids. | MET | Concerns are separated between sections. | Defects are in findings and per-F verdicts in their own list; coverage_audit carries a few substantive gaps (NFR-001..008 in no task, CI 'one week' dropped, matrix mis-mappings) that are not raised as findings, which blurs the audit/finding line only slightly. |
| STR-4 | Navigation aids present (table of contents, cross-references, or index) | MET | Cross-references are present. | Verdict rows say 'Recorded as R1-1', 'reported as R1-2'; coverage_audit says 'reported as R1-4 through R1-9' and 'subject to R1-2'. | MET | Cross-references are present. | Verdict rows say 'See R2-1', 'R2-2'; coverage_audit entries end '(R2-3)', '(R2-2)', '(R2-5)'. |
| STR-5 | Follows conventions of the artifact type | MET | Follows review card YAML conventions and parses. | All claim, fix and affected_action strings that contain colons are double-quoted (e.g. claim: "Drift: Task 18 ..."); no unquoted 'Task N:' scalars; a single comment line (line 5) is valid YAML. | MET | STR-5 is met in variant-2-original | Card 2 parses with yaml.safe_load (9 findings) and carries every key the brief required (reviewer_model_self_report, findings, t1_findings_verdicts, coverage_audit); the fix values that contain a colon and a space are double-quoted strings, so pass 1's claim that YAML rejects them does not hold. The extra key notes_from_reviewer is additive. |
| Subtotal |  | 5/5 |  |  | 5/5 |  |  |

### Clarity (5 criteria)

| Criterion | Meaning | variant-1-original verdict | variant-1-original claim | variant-1-original evidence | variant-2-original verdict | variant-2-original claim | variant-2-original evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| CLR-1 | Unambiguous language (no "should consider", "might", "as appropriate") | MET | Language is unambiguous. | Each claim names the task, the conflicting rule and the effect, e.g. R1-2: 'the handoff record validator requires the cleanup object's keys to equal its existing closed key set'. | MET | Language is unambiguous. | Claims say who does what, e.g. R2-4: 'Task 18 overwrites a cited summary, so Task 16's evidence citation no longer resolves at the final review'. |
| CLR-2 | Concrete rather than abstract (specific actions, not general principles) | MET | Content is concrete. | Findings quote exact lines and name concrete symbols (_need(... _CLEANUP_KEYS, 'bad-cleanup'), 'capture --from', the 64 MiB/50 MB limit). | MET | Content is concrete. | Names concrete files and numbers: the 5,241-line review-input-T3-A2.md, the 2,000-line t3-lc1.md, range-check-pr.md, os.replace, tests/vcs/test_stage_plan_bulky_evidence.py. |
| CLR-3 | Each section has a clear purpose statement or can be summarized in one sentence | MET | Each section has a clear purpose. | Each finding has a distinct affected_action explaining its consequence, and each audit entry states what it covers. | MET | Each section has a clear purpose. | Every finding has affected_action stating the consequence; coverage_audit lists specific spec lines and their plan status. |
| CLR-4 | Acronyms and domain terms defined on first use | MET | Terms are defined at first use. | Terms such as 'commit-planner guard', 'kernel and policy work' and 'slice' are used without definition, but they are plan vocabulary the audience shares and each claim states what it means in context ('Task 3's common summary header'). | NOT MET | Terms are not defined at first use. | Undefined codes appear: 'E1', 'E2', 'LC shape', 'FR-011', 'M-04/M-19', 'S0 stop', 'INF-018', 'NFR-001 to NFR-008' are used without explanation in claims and audit lines. |
| CLR-5 | Actionable next steps or decision points clearly identified | MET | Next steps and decision points are clear. | Fixes are imperative edits; R1-1 requires 'an explicit owner stop for cited prohibited files' and grades the decision items Blocking(Decision). | MET | Next steps and decision points are clear. | Every fix names the task and exact wording to add (R2-3 gives the sentence to insert); R2-1 asks to 'stop for the owner before the end commit'. |
| Subtotal |  | 5/5 |  |  | 4/5 |  |  |

### Risk Coverage (5 criteria)

| Criterion | Meaning | variant-1-original verdict | variant-1-original claim | variant-1-original evidence | variant-2-original verdict | variant-2-original claim | variant-2-original evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| RISK-1 | Identifies at least 3 risks with probability and impact assessment | MET | At least three risks are given with impact; probability is implicit in grade. | Nine graded findings with affected_action stating consequences (e.g. R1-3 'The final managed review rejects a correctly generated prompt summary'); no explicit probability field. | MET | At least three risks are given with impact; probability is implicit in grade. | Nine graded findings (3 Blocking, 4 Medium, 2 Note) with affected_action text, e.g. R2-6 'caught only by the slice-end suite run after Task 13'; no explicit probability field. |
| RISK-2 | Provides mitigation strategy for each identified risk | MET | Each finding has a mitigation. | R1-1 through R1-9 each carry a non-empty fix field. | MET | Each finding has a mitigation. | R2-1 through R2-9 each carry a non-empty fix field. |
| RISK-3 | Addresses failure modes and recovery procedures | MET | Failure modes and recovery are addressed. | R1-4 addresses crash recovery ('a spool file without a summary is recovered as interrupted') and asks for failure-injection checks; R1-1 asks for an owner stop when conversion refuses. | MET | Failure modes and recovery are addressed. | R2-1: the end commit is 'refused by the run's own hook ... with no repair path'; R2-3: a crash can leave a partial committed summary; fix says list cited refusals and stop for the owner. |
| RISK-4 | Considers external dependencies and their failure scenarios | MET | External dependencies and their failure are considered. | R1-1 discusses pre-commit hook absence ('Absence of the pre-commit hook does not prove compliance'); R1-2 depends on the existing handoff.py validator; coverage_audit notes codegraph state was unusable. | MET | External dependencies and their failure are considered. | R2-1 names the pre-commit hook (Task 15) and the PR CI job (Task 16); coverage_audit notes the CI job protects a merge only when the owner makes it a required check. |
| RISK-5 | Includes monitoring or validation mechanism for risk detection | MET | Validation mechanisms for detecting the risks are given. | Fixes add detection tests: failure-injection at publication boundaries (R1-4), same-output/different-exit-code conflict test (R1-5), real-capture-emitted summary in the template comparison test (R1-3). | MET | Validation mechanisms are given. | R2-3 asks for one test per missing behaviour in tests/evidence/test_capture.py; R2-5 a whole-package move test; R2-7 a test recomputing the template counts from qa.md; R2-6 check --files assertions. |
| Subtotal |  | 5/5 |  |  | 5/5 |  |  |

### Invariant & Edge Case Coverage (5 criteria)

| Criterion | Meaning | variant-1-original verdict | variant-1-original claim | variant-1-original evidence | variant-2-original verdict | variant-2-original claim | variant-2-original evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| INV-1 | Addresses boundary conditions for collections (empty, single-element, maximum size) | MET | Collection boundary conditions are considered. | R1-7 covers the 50 MB maximum log and 200-file index/50-commit limits; F5 flags the no-input case for check; R1-6 covers empty/unrecognized output. | MET | Collection boundary conditions are considered. | R2-2 and R2-9 test the 5,241-line and 70,000-line files against limits; F5 flags a call with no mode flag; coverage_audit cites the NFR 50 MB/200-file limits missing from tasks. |
| INV-2 | Handles state variable interactions across component boundaries | MET | State interactions across component boundaries are identified. | R1-2: allow-list in handoff-mark versus the record validator _CLEANUP_KEYS at handoff.py:218-219; R1-3: capture-emitted summary header versus the qa.md FINAL comparison. | MET | State interactions across component boundaries are identified. | R2-4: Task 16 and Task 18 write the same range-check.md; R2-7: the template line count lives in qa.md but the policy module may not read files. |
| INV-3 | Identifies guard condition gaps (missing validation, unguarded type assumptions) | MET | Guard condition gaps are identified. | R1-1: commit-range check cannot see uncommitted files; R1-6: exit zero must not turn failing or unrecognized output into pass. | MET | Guard condition gaps are identified. | R2-1: --range reads only commits so exit 0 while raw logs remain; R2-5: the moved-unchanged exemption has no stage-plan mechanism; R2-6: stage-plan has no evidence check until Task 13. |
| INV-4 | Covers count divergence scenarios (off-by-one, inclusive/exclusive ranges) | NOT MET | Count divergence (off-by-one, inclusive/exclusive ranges) is not examined. | No finding analyses a line-count or range boundary mismatch; the only count discussion (F2 'capped at three tasks') is dismissed as Note, and R1-7 is about missing limits rather than count divergence. | MET | Count divergence is examined. | R2-2: the generic limit may sit above 5,241 lines; R2-7: 'template line count plus one line per slot plus the margin' has no source for the counts; R2-9: a 70,000-line fixture counted only if it contains pytest result lines. |
| INV-5 | Considers interaction effects when features or components combine | MET | Interaction effects of combined components are considered. | R1-1 combines Task 6's cited-evidence refusal with Task 18's conversion and the range check; R1-3 combines Task 3/5 summary headers with Task 12's comparison. | MET | Interaction effects of combined components are considered. | R2-1 combines Task 6 refusal, Task 15 hook, Task 16 CI and Task 18 conversion; R2-4 combines Tasks 16 and 18 on one file; R2-5 combines the guard with the archive move. |
| Subtotal |  | 4/5 |  |  | 5/5 |  |  |

### Qualitative summary and combined scores

| Candidate | Total MET | Denominator | Qualitative | Quantitative | Combined |
| --- | --- | --- | --- | --- | --- |
| variant-1-original | 29 | 30 | 0.96666666666666667 | 0.98124999999999996 | 0.97395833333333326 |
| variant-2-original | 29 | 30 | 0.96666666666666667 | 1 | 0.98333333333333339 |

### Edge Case Floor Check

| Candidate | Invariant subtotal | Eligible |
| --- | --- | --- |
| variant-1-original | 4/5 | true |
| variant-2-original | 5/5 | true |

Floor suspended: false
Floor warning: None

### Selected base

variant-1-original
<!-- END VALIDATED SCORING -->

## Combined score and tiebreaker

variant_score = 0.5 x quant + 0.5 x qual: A = 0.97396, B = 0.98333. The two are within 5 percent (0.0094), so the tiebreaker protocol runs.

- Level 1, debate performance (points won in Step 2, `rounds/scoring-matrix.md`): A won C-002, C-005, C-006, C-007, C-008, C-009, C-010, C-011, X-003, X-004 (10 points); B won C-003, C-004, C-012, C-013, C-014, C-015, C-016 (7 points); the rest tied. A wins level 1.

Selected base: variant-1-original (haiku:analyzer, reviewer 1). Both variants meet the edge-case floor (A 4 of 5, B 5 of 5). B's findings that A lacks (R2-2, R2-3 parts 2 and 3, R2-4 to R2-9) are carried into the merged register by the refactor plan.
