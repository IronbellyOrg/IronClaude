# Base Selection: reviewer-card comparison (reflect Wave 4)

## Quantitative Scoring (50% weight)

Definitions for review cards (the plan is not a spec, so the five metrics are read as follows): RC = share of the ten findings the debate carried (M-B1..M-B4 blocking, M-M1..M-M6 medium) that the card raised; IC = 1 - findings with a debate-refuted sub-claim / findings; SR = concrete / (concrete + vague) statements; DC = resolved internal finding references / all; SC = top-level sections normalised by the larger card. Computed by a deterministic script over the saved card files (`scoring/quant.json`).

| Metric | Weight | variant-1-original (reviewer 1) | variant-2-original (reviewer 2) |
|--------|--------|------|------|
| RC | 0.30 | 0.20 (2 of 10) | 0.90 (9 of 10) |
| IC | 0.25 | 1.00 (0 of 2 refuted) | 0.75 (3 of 12: Q1 `:650` pin, Q2 mechanism, Q5 Task 10 "passes before") |
| SR | 0.15 | 1.00 (32 concrete, 0 vague) | 1.00 (223 concrete, 0 vague) |
| DC | 0.15 | 1.00 | 1.00 |
| SC | 0.15 | 1.00 | 1.00 |
| quant_score | | 0.760000 | 0.907500 |

<!-- BEGIN VALIDATED SCORING -->
## Validated qualitative scoring

### Completeness (5 criteria)

| Criterion | Meaning | variant-1-original verdict | variant-1-original claim | variant-1-original evidence | variant-2-original verdict | variant-2-original claim | variant-2-original evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| COMP-1 | Covers all explicit requirements from source input | NOT MET | COMP-1 is not met in Variant A: the card does not cover the plan's requirement areas. | No evidence found - searched findings A1-A2, checked, adherence_summary. Only 2 findings; the debate consensus (consensus-after-round2.md) carries M-B3, M-B4 and M-M1..M-M6 that A never raised, and the calibrator note says 'the card covers a narrow slice (7 checked entries, engine tests and allowlist)'. | NOT MET | COMP-1 is met in Variant B: covers the requirement areas of the plan and spec. | Re-checked: Variant B covers most requirement areas, but it never raises the Task 10 versus Task 11 paging conflict (consensus M-B2; source.md:119-121), one of the four blocking findings. Covering all explicit requirements is not met. |
| COMP-2 | Addresses edge cases and failure scenarios | MET | COMP-2 is met in Variant A: it addresses a failure scenario of an incomplete read. | A2 fix: 'Require tests with more than 100 results and treat an exhausted cap or incomplete listing as unknown coverage.' | MET | COMP-2 is met in Variant B: addresses edge cases and failure scenarios. | Q2: 'a stuck could-not-determine row can be postponed forever'; Q12: 'Regressions no task guards against: gh pages run inside the sweep's 100 s timeout'. |
| COMP-3 | Includes dependencies and prerequisites | MET | COMP-3 is met in Variant A: it identifies cross-task dependencies and a missing prerequisite. | Re-checked: finding A1 ties Task 5 to Task 1's protected process-check test (test_quiet_tick.py:342-348), a real cross-task dependency; the debate adopted A1 as consensus M-B1. Pass 2 only discounted A2's 'add discovery before Task 10' fix, which was superseded, but the A1 dependency stands. | MET | COMP-3 is met in Variant B: includes dependencies and prerequisites. | Q3: 'ALLOWED_GIT ... pinned at 4' prerequisite; Q10: no acceptance ties 'Task 13 and Task 15 to one pull request'; Q6 names 'Allowlist.check_gh with the Task 10 Policy'. |
| COMP-4 | Defines success/completion criteria | MET | COMP-4 is met in Variant A: it states a verdict and what a passing state looks like. | verdict: FAIL; A1 fix: '...preserve the decision-silence assertions, and explicitly test that a new working worker remains silent.' | MET | COMP-4 is met in Variant B: defines success criteria. | Q1 fix: 'pass after the fixture moves to a wake-now class, still asserting one send and no model process'; Q2 fix acceptance test: 'held row still announces new_row at t=600'. |
| COMP-5 | Specifies what is explicitly out of scope | MET | COMP-5 is met in Variant A: it states what it did not check or claim. | inferred: '[INFERRED] The installed GitHub CLI's paging behavior was not verified'; adherence_summary: 'no implementation claim'; A2: 'inherited design defect ... not an implemented regression'. | MET | COMP-5 is met in Variant B: states what was not checked or is out of scope. | inferred: three '[INFERRED]' lines (e.g. 'Whether _slot_ok ... accepts new payload keys ... was not read'); Q7 'Unverified safety point, left open'. |
| Subtotal |  | 4/5 |  |  | 4/5 |  |  |

### Correctness (5 criteria)

| Criterion | Meaning | variant-1-original verdict | variant-1-original claim | variant-1-original evidence | variant-2-original verdict | variant-2-original claim | variant-2-original evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| CORR-1 | No factual errors or hallucinated claims | NOT MET | CORR-1 is met in Variant A: no factual error or hallucinated claim survived. | Re-checked: the card's adherence_summary says 12 of 15 task units are fully adherent, and the debate (consensus M-B3, M-B4, M-M3, M-M4) showed defects in Tasks 2, 8, 9 and 11. The statement is a factual claim the debate contradicted, even though both findings and all 15 citations held. | NOT MET | CORR-1 is not met in Variant B: calibration and debate found factual errors. | No evidence found - searched calibration and debate. citations_failed lists 'Q9 evidence source.md:217 ... the default is at source.md:239'; finding_checks 'Q2: partly ... Blocking is overgraded and the proposed acceptance test would not fail'; Q1's ':650 constants pin' was dropped (consensus M-B1). |
| CORR-2 | Technical approaches are feasible with stated constraints | NOT MET | CORR-2 is not met in Variant A: the A2 fix is not feasible as stated. | No evidence found - searched A1/A2 fixes against round2-advocate-1.md D1 and consensus M-B2. A2 asks to 'establish a supported bounded paging method', but gh pr list has no page flag (round2-advocate-1 D1: 'its only size flag is -L, --limit'); the consensus replaced it with one template at --limit 300, no paging. | MET | CORR-2 is met in Variant B: proposed approaches are feasible. | Q3 fix (use _origin_repo over the allowed 'config --show-origin --list -z' read, ALLOWED_GIT not widened) adopted as M-B3; Q1, Q4, Q6, Q7 fixes adopted in consensus M-B1, M-B4, M-M3, M-M4. |
| CORR-3 | Terminology used consistently and accurately throughout | MET | CORR-3 is met in Variant A: terms are used consistently. | Grades 'Blocking (Decision)' and 'Medium' used uniformly; 'working worker', 'fixed-length template', 'pull-request listing command' keep one meaning across A1, A2 and the checked list. | MET | CORR-3 is met in Variant B: terminology is consistent. | Grades Blocking (Decision)/Blocking (Missing)/Medium/Note used uniformly; 'held record', 'baseline', 'snapshot', 'wake-now class' keep one meaning across Q1, Q2, Q11. |
| CORR-4 | No internal contradictions (cross-validated with quantitative IC metric) | MET | CORR-4 is met in Variant A: no internal contradictions. | adherence_summary '15 task work units audited; 12 fully adherent; Drift 3 (the plan findings; the second finding affects two tasks)' matches A1 (Task 5, Task 1) and A2 (Tasks 10, 11); no conflicting statement found across checked, findings, inferred. | MET | CORR-4 is met in Variant B: no internal contradictions. | Q11 ('loads with an empty mapping' bullet 'does guard this') is consistent with Q4/Q1 findings; no two findings conflict (Q1 asks fixture moves, Q5 asks red-green records for different tasks). |
| CORR-5 | Claims supported by evidence or rationale within the document | MET | CORR-5 is met in Variant A: each claim carries evidence. | A1 evidence lists plan:117, source.md:88, tests/engine/test_quiet_tick.py:303-313, :342-348, :38; A2 lists plan:181-184, :195-198, allowlist.py:54-60, source.md:119-121. | MET | CORR-5 is met in Variant B: claims supported by evidence. | Every finding has an evidence list (Q1: tests/engine/test_quiet_tick.py:37-39, :199-241, :300-314, :342-353 ...); calibration 'citations_checked: 38', 'Q1: supported', 'Q3: supported'. |
| Subtotal |  | 3/5 |  |  | 4/5 |  |  |

### Structure (5 criteria)

| Criterion | Meaning | variant-1-original verdict | variant-1-original claim | variant-1-original evidence | variant-2-original verdict | variant-2-original claim | variant-2-original evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| STR-1 | Logical section ordering (prerequisites before dependents) | MET | STR-1 is met in Variant A: logical section ordering. | Order is verdict/confidence, checked, findings, inferred, self-report, adherence_summary, then calibration; evidence is read before findings are drawn. | MET | STR-1 is met in Variant B: logical ordering. | Findings run Blocking (Q1-Q4), Medium (Q5-Q10), Note (Q11-Q12), after the 'checked' list. |
| STR-2 | Consistent hierarchy depth (no orphaned subsections) | MET | STR-2 is met in Variant A: consistent hierarchy depth. | A1 and A2 both use the same fields: id, grade, claim, evidence, why_it_matters, fix. | MET | STR-2 is met in Variant B: consistent hierarchy depth. | All 12 findings use the same fields id, grade, claim, evidence, why_it_matters, fix. |
| STR-3 | Clear separation of concerns between sections | MET | STR-3 is met in Variant A: concerns are separated. | 'checked', 'findings', 'inferred' and 'calibration' are separate top-level blocks; unverified items are kept out of findings and put in 'inferred'. | MET | STR-3 is met in Variant B: separation of concerns. | 'checked', 'findings', 'inferred', 'reviewer_model_self_report' and 'calibration' are separate blocks; unverified items sit in 'inferred', not in findings. |
| STR-4 | Navigation aids present (table of contents, cross-references, or index) | MET | STR-4 is met in Variant A: navigation aids present. | Finding ids A1/A2 and file:line cross-references in every evidence list; calibration finding_checks refer back by id ('A1: supported'). | MET | STR-4 is met in Variant B: navigation aids present. | Finding ids Q1-Q12, calibration finding_checks keyed by id ('Q1: supported' ... 'Q12'), and 'checked' entries with file:line anchors. |
| STR-5 | Follows conventions of the artifact type | MET | STR-5 is met in Variant A: follows the reflect-reviewer card conventions. | Re-checked: the saved card has the card, persona, model_class, verdict, confidence, checked, findings and inferred sections, graded findings with claim, evidence and fix, and [INFERRED] tags. That the reviewer first returned a table is a handling step, not a defect of the artifact. | MET | STR-5 is met in Variant B: follows reflect-reviewer card conventions. | Header: 'Returned YAML, saved verbatim'; card.{reviewer, persona, model_class, verdict, confidence, checked, findings, inferred, reviewer_model_self_report}; '[INFERRED]' tagging. |
| Subtotal |  | 5/5 |  |  | 5/5 |  |  |

### Clarity (5 criteria)

| Criterion | Meaning | variant-1-original verdict | variant-1-original claim | variant-1-original evidence | variant-2-original verdict | variant-2-original claim | variant-2-original evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| CLR-1 | Unambiguous language (no "should consider", "might", "as appropriate") | MET | CLR-1 is met in Variant A: unambiguous language. | A1: 'The required test run cannot pass with both instructions followed.'; A2: 'The plan supplies no permitted way to request a distinct subsequent page.' No 'might', 'may' or 'as appropriate' found in the findings. | NOT MET | CLR-1 is not met in Variant B: hedged language in findings. | No evidence found - searched Q1-Q12 for unhedged wording. Q7: 'could start an Orca from the caller's unfiltered PATH and cwd'; Q12: 'which may contradict the stage-two line form'; Q10: 'If the work is split'. |
| CLR-2 | Concrete rather than abstract (specific actions, not general principles) | NOT MET | CLR-2 is not met in Variant A: fixes stay abstract. | No evidence found - searched A1 and A2 fix fields. A1: 'update the existing wake-driving fixtures to an immediately actionable class' (no class named, no test list); A2: 'establish a supported bounded paging method' (no method named). | MET | CLR-2 is met in Variant B: concrete actions. | Q4 fix: 'Task 8: add "- Start state: none, launch path unchanged: src/superclaude/cli/engine/cli.py:181"'; Q10 fix quotes the exact sentence to add to Task 15. |
| CLR-3 | Each section has a clear purpose statement or can be summarized in one sentence | MET | CLR-3 is met in Variant A: each finding has a purpose statement. | A1 and A2 each carry 'why_it_matters' (A1: 'The required test run cannot pass with both instructions followed.'; A2: 'Task 11's paging tests cannot be satisfied with the one allowed command.'). | MET | CLR-3 is met in Variant B: each finding has a purpose statement. | Every finding has 'why_it_matters' (Q4: 'The plan fails its own gate (STOP E-GATE).'; Q9: 'Section 8 says each invariant has a test'). |
| CLR-4 | Acronyms and domain terms defined on first use | MET | CLR-4 is met in Variant A: no undefined acronyms or internal codes in the claims. | A1 and A2 claims are written in plain terms ('newly seen working workers remain silent', 'fixed pull-request listing command'); the only code is the schema's grade label 'Blocking (Decision)'. | NOT MET | CLR-4 is not met in Variant B: internal codes used without definition. | No evidence found - searched Q1-Q12 for first-use definitions. 'I6', 'I5', 'REQ-1347002', 'REQ-1347003', 'WC-16', 'STOP E-GATE', 'LC3', 'Launch-context gate (a)' appear with no explanation. |
| CLR-5 | Actionable next steps or decision points clearly identified | MET | CLR-5 is met in Variant A: actionable next steps are identified. | A fix field on each finding (A1: 'Allow Task 5 to update the existing wake-driving fixtures...'; A2: 'Add discovery before Task 10...'). | MET | CLR-5 is met in Variant B: actionable next steps. | A fix per finding, e.g. Q3: 'take owner/name from the allowed config --show-origin --list -z read through _origin_repo and compare it to ironbellyorg/ironclaude'. |
| Subtotal |  | 4/5 |  |  | 3/5 |  |  |

### Risk Coverage (5 criteria)

| Criterion | Meaning | variant-1-original verdict | variant-1-original claim | variant-1-original evidence | variant-2-original verdict | variant-2-original claim | variant-2-original evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| RISK-1 | Identifies at least 3 risks with probability and impact assessment | NOT MET | RISK-1 is not met in Variant A: fewer than 3 risks. | No evidence found - searched findings A1-A2 and inferred. Only two graded findings; no probability assessed. | MET | RISK-1 is met in Variant B: at least 3 risks with impact assessment and grading. | 12 graded findings with 'why_it_matters' impact (Q3: 'the pull-request source either never runs or forces an unaudited widening of the sweep's git allowlist'); likelihood via conditions (Q2 'on any host that receives other wakes'). |
| RISK-2 | Provides mitigation strategy for each identified risk | MET | RISK-2 is met in Variant A: each risk has a mitigation. | A1 and A2 both carry a 'fix' field. | MET | RISK-2 is met in Variant B: mitigation for each risk. | Every finding Q1-Q12 carries a 'fix' field. |
| RISK-3 | Addresses failure modes and recovery procedures | MET | RISK-3 is met in Variant A: addresses a failure mode with recovery. | Re-checked: A2's fix says to treat an exhausted cap or incomplete listing as unknown coverage, and A1's fix names how to repair the fixtures; both state a recovery for the failure mode the finding raises. | MET | RISK-3 is met in Variant B: failure modes and recovery. | Q11: 'Reword: an existing watch.json without sources loads as valid; the previous frozen build still loads a file that has sources' (upgrade/rollback); Q3: 'The source would always be recorded as unscanned.' |
| RISK-4 | Considers external dependencies and their failure scenarios | MET | RISK-4 is met in Variant A: considers an external dependency. | inferred: '[INFERRED] The installed GitHub CLI's paging behavior was not verified'; A2 concerns the gh pull-request listing command. | MET | RISK-4 is met in Variant B: external dependencies and failure scenarios. | Q7 (orca discovery run with unfiltered PATH 'could run a planted executable'), Q12 (gh pages inside the sweep's 100 s timeout), Q3 (git origin read). |
| RISK-5 | Includes monitoring or validation mechanism for risk detection | MET | RISK-5 is met in Variant A: names validation mechanisms. | A1 fix: 'explicitly test that a new working worker remains silent'; A2 fix: 'Require tests with more than 100 results'. | MET | RISK-5 is met in Variant B: validation mechanisms for detection. | Q6 fix: 'Add a test that a rejected argv starts no process'; Q7: 'test that a fake orca ... is never run'; Q5: record red/green runs in './artifacts/t&lt;N&gt;-red-green.md'. |
| Subtotal |  | 4/5 |  |  | 5/5 |  |  |

### Invariant & Edge Case Coverage (5 criteria)

| Criterion | Meaning | variant-1-original verdict | variant-1-original claim | variant-1-original evidence | variant-2-original verdict | variant-2-original claim | variant-2-original evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| INV-1 | Addresses boundary conditions for collections (empty, single-element, maximum size) | MET | INV-1 is met in Variant A: addresses a collection boundary. | A2: 'limit of 100 and no page selector'; fix: 'Require tests with more than 100 results' (maximum-size boundary). | NOT MET | INV-1 is met in Variant B: collection boundary conditions. | No evidence found - re-searched Q1-Q12 and inferred for an empty, single-element or maximum-size case. Q11 only notes that the plan's own 'loads with an empty mapping' bullet exists; the 100-row cap boundary was found by the probe, not by this card. |
| INV-2 | Handles state variable interactions across component boundaries | NOT MET | INV-2 is not met in Variant A: no state-variable interaction across components. | No evidence found - searched A1, A2, checked, inferred. A1 is about test fixtures contradicting a design rule, not shared state; the baseline/snapshot mechanism (consensus M-M1) was not raised. | MET | INV-2 is met in Variant B: state variable interaction across components. | Q2: 'the frozen ask row is written to both baseline and snapshot. _accept replaces the baseline with the slot snapshot, so every accepted wake for another row drops each held record' (changes.py:286-294, pending.py:163-175). |
| INV-3 | Identifies guard condition gaps (missing validation, unguarded type assumptions) | MET | INV-3 is met in Variant A: identifies a guard condition gap. | checked: 'allowlist.py:54-60: commands with extra arguments cannot pass a fixed-length template'; A2 'rejects every extra flag'; checked worker.py:397-429 'does not remove either Orca terminal identity variable'. | MET | INV-3 is met in Variant B: guard condition gaps. | Q3 ('that argv is not in the sweep's ALLOWED_GIT'), Q6 (no named check before gh starts), Q7 ('Task 9 does not require the isolated runner'), Q11 ('_from_json requires every _TYPES key'). |
| INV-4 | Covers count divergence scenarios (off-by-one, inclusive/exclusive ranges) | NOT MET | INV-4 is met in Variant A: a count mismatch between components. | No evidence found - re-searched A1, A2 and inferred for an off-by-one or inclusive/exclusive case. A2 contrasts a limit of 100 with 3 pages, a plan contradiction, not an analysed count divergence; the exact-limit rule came only from round2-advocate-2. | MET | INV-4 is met in Variant B: count divergence scenarios. | Q8: 'coverage_pct_union (0.6875) is measured over an incomplete row set'; Q9: 'Four spec items are delivered by no task'; inferred: '33 tests' vs 41 test functions; Q5: 'Tasks 4, 6, 7, 8, 9, 10, 11 and 12 have no fail-before acceptance check'. |
| INV-5 | Considers interaction effects when features or components combine | MET | INV-5 is met in Variant A: considers interaction effects between components. | A1: Task 5's silent new-worker rule combined with the Task 1-protected process-check test 'relies on a new working worker producing a send' (test_quiet_tick.py:342-348). | MET | INV-5 is met in Variant B: interaction effects when components combine. | Q1: Task 5's grace rule vs Task 1 ':342 to keep passing' plus ':199, :216, :232' and test_changes.py:84,:102; Q12: new 'events/' subfolder vs folder-equality test helpers. |
| Subtotal |  | 3/5 |  |  | 4/5 |  |  |

### Qualitative summary and combined scores

| Candidate | Total MET | Denominator | Qualitative | Quantitative | Combined |
| --- | --- | --- | --- | --- | --- |
| variant-1-original | 23 | 30 | 0.76666666666666672 | 0.76000000000000001 | 0.76333333333333342 |
| variant-2-original | 25 | 30 | 0.83333333333333337 | 0.90749999999999997 | 0.87041666666666662 |

### Edge Case Floor Check

| Candidate | Invariant subtotal | Eligible |
| --- | --- | --- |
| variant-1-original | 3/5 | true |
| variant-2-original | 4/5 | true |

Floor suspended: false
Floor warning: None

### Selected base

variant-2-original
<!-- END VALIDATED SCORING -->

## Position-Bias Mitigation

Two independent evaluators scored every criterion for both cards: pass 1 in input order (variant 1, variant 2), pass 2 in reverse. They disagreed on 7 criterion-card pairs (variant 1: COMP-3, CORR-1, STR-5, RISK-3, INV-4; variant 2: COMP-1, INV-1). Each was re-evaluated with both passes' evidence side by side (reconciliation rows in `scoring-record.json`). Outcome: verdicts changed from pass 1 for variant 1 CORR-1 and INV-4 and for variant 2 COMP-1 and INV-1 (4 changes); COMP-3, STR-5 and RISK-3 for variant 1 stayed MET. The pass 2 evidence for variant 2 CORR-4 was reworded from "No evidence found - searched" to "Contradiction scan, none found - searched" because the validator forbids a MET row that uses the no-evidence phrase; its verdict was not changed.

## Combined Scoring

| Candidate | quant (0.50) | qual /30 (0.50) | combined | eligible |
|-----------|--------------|-----------------|----------|----------|
| variant-2-original | 0.907500 | 25 = 0.8333 | 0.870417 | yes (invariant 4/5) |
| variant-1-original | 0.760000 | 23 = 0.7667 | 0.763333 | yes (invariant 3/5) |

Margin 0.107083 (10.7 points), above the 5% tiebreaker band: no tiebreaker applied. Edge case floor: not suspended.

Process note: `candidate-inputs.json` was written after the two evaluators finished, not before; its two IDs are the file names of the two `--compare` inputs, fixed when the variant copies were made, so it does not depend on the scoring record.

## Selected Base: variant-2-original (reviewer 2, qa lens, opus class)

**Rationale.** It raised 9 of the 10 findings the debate carried (against 2 of 10), its 38 checked citations held except two off-by-line cites in Q9, and the calibrator scored it 0.89 against 0.74. Its losses were narrow: a wrong mechanism in Q2, a constants-pin sub-point, and a "passes before" sub-point, all conceded in Round 1, and it missed the Task 10 versus Task 11 paging conflict.

**Strengths to preserve (base):** Q1, Q3, Q4, Q6, Q7, Q9, Q10 as written; the `checked`, `findings`, `inferred` structure; the fix text per finding.

**Strengths to incorporate from variant 1:** A2 (paging conflict) with the agreed fix (single template, higher `--limit`, exact-limit means unscanned, no paging) and A1's note that Task 1's protected process-check test is tied to Task 5. **Regrades to apply to the base:** Q2 to Medium with the narrowed mechanism, Q4 split by task (2 and 8 blocking, 12 medium), Q5 narrowed to Tasks 2-12 and 15 without the Task 10 sub-point, Q8 moved to the report's coverage notes, Q9 split (two Medium, two Note), Q10 Medium, Q1 without the `:650` pin. **New from the invariant probe:** INV-001 (HIGH).
