# Base Selection: reviewer-card comparison (reflect Wave 4, second review)

## Quantitative Scoring (50% weight)

Definitions for review cards: RC = share of the ten findings the debate carried (M-B1..M-B5 blocking, M-M1..M-M5 medium) that the card raised; IC = 1 - findings with a debate-refuted sub-claim / findings; SR = concrete / (concrete + vague) statements; DC = resolved internal finding references / all; SC = top-level sections normalised by the larger card. Computed by a deterministic script over the saved card files (`scoring/quant.json`).

| Metric | Weight | variant-1-original (reviewer 1) | variant-2-original (reviewer 2) |
|--------|--------|------|------|
| RC | 0.30 | 0.30 (3 of 10) | 0.90 (9 of 10) |
| IC | 0.25 | 0.33 (2 of 3 findings had a refuted sub-claim: A1 other-row-kind variant, A2 silent-loss consequence) | 0.91 (1 of 11: Q2 consequence) |
| SR | 0.15 | 1.00 | 1.00 |
| DC | 0.15 | 1.00 | 0.85 |
| SC | 0.15 | 1.00 | 1.00 |
| quant_score | | 0.623333 | 0.924196 |

<!-- BEGIN VALIDATED SCORING -->
## Validated qualitative scoring

### Completeness (5 criteria)

| Criterion | Meaning | variant-1-original verdict | variant-1-original claim | variant-1-original evidence | variant-2-original verdict | variant-2-original claim | variant-2-original evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| COMP-1 | Covers all explicit requirements from source input | MET | Covers all explicit requirements from source input | adherence_summary: spec_units_audited 15; fixed_checks F1-F14 each given a status; checked lists all 15 tasks and source.md:285-311 | MET | Covers all explicit requirements from source input | checked reads plan:1-310, REQ coverage by Grep, source.md:96-145 and 240-311; fixed_checks F1-F14; Q10 coverage matrix 'only Revision 1 rows are lines 292, 302, 303' |
| COMP-2 | Addresses edge cases and failure scenarios | MET | Addresses edge cases and failure scenarios | A1: empty old baseline and baseline with only another row kind; A2: older pending wake accepted or refused on retry | MET | Addresses edge cases and failure scenarios | Q3: pr_new raises ValueError in Task 5; Q2: failed resend keeps old snapshot; Q1: fixtures in test_pending/test_send/test_module/test_cli that break |
| COMP-3 | Includes dependencies and prerequisites | MET | Includes dependencies and prerequisites | checked: 'Read all 15 tasks, their dependencies and acceptance criteria'; F12 'Status edits have ordered dependencies' | MET | Includes dependencies and prerequisites | Q3: 'pr_new is added to KIND_ORDER only in Task 11 (plan:223) ... Task 12 (plan:239)' versus use in Task 5; Q5: Task 3 needs fake_modules.py |
| COMP-4 | Defines success/completion criteria | MET | Defines success/completion criteria | verdict FAIL, confidence 0.91, adherence_summary counts (fully_adherent 12, drift 3); A1 fix 'Extend the upgrade acceptance case to an empty old baseline' | MET | Defines success/completion criteria | verdict FAIL, confidence 0.8; Q6 fix adds 'one acceptance line: a self-test showing the check fails on a gh list outside the template'; Q9 fix adds a date search to Task 14 acceptance lines |
| COMP-5 | Specifies what is explicitly out of scope | MET | Specifies what is explicitly out of scope | limitations: 'No commands, tests, live host checks or file changes were performed'; F2 'behavior above 100 results remains explicitly unverified' | MET | Specifies what is explicitly out of scope | inferred: '[INFERRED] I did not reopen every line cite in Tasks 3, 6 and 7'; Q10/Q11 labelled Note 'plan text is unaffected' / 'None changes an outcome' |
| Subtotal |  | 5/5 |  |  | 5/5 |  |  |

### Correctness (5 criteria)

| Criterion | Meaning | variant-1-original verdict | variant-1-original claim | variant-1-original evidence | variant-2-original verdict | variant-2-original claim | variant-2-original evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| CORR-1 | No factual errors or hallucinated claims | NOT MET | No factual errors or hallucinated claims | No evidence found - searched A1-A3 and fixed_checks against debate/consensus-after-round2.md: wording lists 'A2's rows discarded silently ... overstated'; F1 and F5 marked 'fixed' but M-B4 (four more test files) and M-B5 (pr_new missing from KIND_ORDER, ValueError) show they are not | NOT MET | No factual errors or hallucinated claims | Re-checked: variant 2 graded F10 fixed, which consensus M-B3 contradicts (plan:159 against plan:161), and Q2's 'cannot pass' was called overstated by the calibrator and both advocates. Not free of factual errors, although all 37 opened citations held. |
| CORR-2 | Technical approaches are feasible with stated constraints | MET | Technical approaches are feasible with stated constraints | A3 fix (replace unchanged-files wording with a never-delete/never-reset rule) matches consensus M-B3; A2 fix (Task 5 owns preserving state through accepted resend) matches M-B2 | MET | Technical approaches are feasible with stated constraints | Q4 fix states the mapping (pr: rows to pull-request source, inbox: rows to inbox source, others to worker scan); adopted in consensus M-B1; Q3 fix adopted as M-B5 |
| CORR-3 | Terminology used consistently and accurately throughout | NOT MET | Terminology used consistently and accurately | Re-checked: variant 1 gives A3 severity MEDIUM but grade Blocking (Decision) while A1 and A2 carry HIGH and Blocking (Decision); two overlapping scales (severity and grade) are used with no stated mapping, so terminology is not used consistently. | MET | Terminology used consistently and accurately | One scheme: grades 'Blocking (Decision)', 'Medium', 'Note'; KIND_ORDER, CLASSES, Row used consistently across Q1-Q11 |
| CORR-4 | No internal contradictions (cross-validated with quantitative IC metric) | MET | No internal contradictions | Contradiction scan, none found - searched findings A1-A3, fixed_checks F1-F14 and adherence_summary (drift 3 = A1, A2, A3; F6, F10, F13 'partly' point to A2, A3, A1) | MET | No internal contradictions | Contradiction scan, none found - searched Q1-Q11 and fixed_checks (F1/F6/F13 'partly' point to Q1/Q2/Q4; F3 'fixed' with the weakness noted separately as Q6) |
| CORR-5 | Claims supported by evidence or rationale within the document | MET | Claims supported by evidence or rationale within the document | Each finding carries an evidence list with file:line cites (A2: pending.py:163-175, :345-362, :389-404); calibration citations_checked 31, citations_failed [] | MET | Claims supported by evidence or rationale within the document | Q1 evidence lists tests/coord_watch/test_pending.py:40, test_send.py:153-173, test_module.py:42, models.py:117-126; every finding has an evidence array; invariant-probe confirmed M-B4 cites at test_module.py:42, test_send.py:153-173, test_cli.py:564-565 |
| Subtotal |  | 3/5 |  |  | 4/5 |  |  |

### Structure (5 criteria)

| Criterion | Meaning | variant-1-original verdict | variant-1-original claim | variant-1-original evidence | variant-2-original verdict | variant-2-original claim | variant-2-original evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| STR-1 | Logical section ordering (prerequisites before dependents) | MET | Logical section ordering | Card order: checked, findings, fixed_checks, adherence_summary, inferred, limitations, then calibration | MET | Logical section ordering | Card order: checked, findings Q1-Q11 (Blocking, then Medium, then Note), fixed_checks, inferred, reviewer_model_self_report |
| STR-2 | Consistent hierarchy depth (no orphaned subsections) | MET | Consistent hierarchy depth | All three findings use the same keys (id, category, severity, grade, claim, evidence, why_it_matters, fix) | MET | Consistent hierarchy depth | Every finding uses id, grade, claim, evidence, why_it_matters, fix |
| STR-3 | Clear separation of concerns between sections | MET | Clear separation of concerns | Separate blocks for findings, fixed_checks, adherence_summary, inferred and limitations | MET | Clear separation of concerns | Separate blocks: checked, findings, fixed_checks, inferred; Notes Q10/Q11 graded apart from Blocking/Medium |
| STR-4 | Navigation aids present (table of contents, cross-references, or index) | MET | Navigation aids present | Stable ids A1-A3 and F1-F14; cross-references 'See A2', 'See A3', 'See A1' in fixed_checks | MET | Navigation aids present | Ids Q1-Q11 and F1-F14; fixed_checks cross-reference e.g. 'see Q1', 'see Q3', 'Q6' |
| STR-5 | Follows conventions of the artifact type | NOT MET | Follows conventions of the artifact type | Re-checked: the header leaves model_class null and the self report says the model class is not exposed (variant-1-original.md lines 5 and 131), which the heterogeneous-reviewer card convention needs; the calibrator also flagged it. Other sections follow the convention, but the header breach is enough. | MET | Follows conventions of the artifact type | Re-checked: the header holds reviewer, persona, model_class opus, verdict and confidence; findings carry claim, evidence, why_it_matters and fix; fixed_checks, [INFERRED] tags and a self report are present; Q1 to Q3 name the affected action or test in why_it_matters. |
| Subtotal |  | 4/5 |  |  | 5/5 |  |  |

### Clarity (5 criteria)

| Criterion | Meaning | variant-1-original verdict | variant-1-original claim | variant-1-original evidence | variant-2-original verdict | variant-2-original claim | variant-2-original evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| CLR-1 | Unambiguous language (no "should consider", "might", "as appropriate") | MET | Unambiguous language | Contradiction scan, none found - searched the card for 'should consider', 'might', 'as appropriate'; hedging is confined to [INFERRED] tags | MET | Unambiguous language | Contradiction scan, none found - searched the card for 'should consider', 'might', 'as appropriate'; hedging only in [INFERRED] tags |
| CLR-2 | Concrete rather than abstract (specific actions, not general principles) | MET | Concrete rather than abstract | Re-checked: every finding cites file:line, A2's fix names the exact test (older pending wake, held row, retry, reload, timer survives) and A3's fix gives the replacement sentence. A1's fix is the least concrete, but the criterion is met on balance. | MET | Concrete rather than abstract | Q4 fix: 'rows with the pr: prefix belong to the pull-request source, rows with inbox: to the inbox source'; Q3 fix: 'Add pr_new, pr_gone and inbox_new to KIND_ORDER as urgent kinds in Task 5'; Q9 'Add lines 164 and 165' |
| CLR-3 | Each section has a clear purpose statement or can be summarized in one sentence | MET | Each section has a clear purpose | counting_unit 'One numbered plan task, reviewed statically ...'; each finding's claim and why_it_matters states one purpose | MET | Each section has a clear purpose | Each finding opens with a one-sentence claim naming the task and plan line; inferred block purpose is explicit |
| CLR-4 | Acronyms and domain terms defined on first use | MET | Acronyms and domain terms defined on first use | why_it_matters glosses terms in plain words, e.g. 'preserving the original 600-second hold while a pending send retries', 'announcing a newly actionable worker immediately after an upgrade' | NOT MET | Acronyms and domain terms defined on first use | No evidence found - searched Q1-Q11 for glosses of KIND_ORDER, VERBS, the 'stand-in', t5-fixture-moves.md, _sorted and WC-16; they are used bare, assuming the reader knows the code |
| CLR-5 | Actionable next steps or decision points clearly identified | MET | Actionable next steps or decision points identified | Each finding ends with a fix; A3 fix: 'Replace the unchanged-files instruction with a prohibition on deleting or resetting diagnostic state' | MET | Actionable next steps or decision points identified | Every finding has a fix, e.g. Q1 'Widen the search in plan:124 to all of tests/coord_watch and tests/engine'; Q2 gives two alternatives for the owner to pick |
| Subtotal |  | 5/5 |  |  | 4/5 |  |  |

### Risk Coverage (5 criteria)

| Criterion | Meaning | variant-1-original verdict | variant-1-original claim | variant-1-original evidence | variant-2-original verdict | variant-2-original claim | variant-2-original evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| RISK-1 | Identifies at least 3 risks with probability and impact assessment | NOT MET | Identifies at least 3 risks with probability and impact | No evidence found - searched A1-A3, inferred, limitations for a per-finding probability; only severity and a card-level confidence 0.91 are given | NOT MET | Identifies at least 3 risks with probability and impact | No evidence found - searched Q1-Q11, inferred for a per-finding probability; only grades and a card-level confidence 0.8 are given |
| RISK-2 | Provides mitigation strategy for each identified risk | MET | Mitigation for each identified risk | A1, A2 and A3 each have a fix field | MET | Mitigation for each identified risk | Q1-Q11 each carry a fix field |
| RISK-3 | Addresses failure modes and recovery procedures | MET | Addresses failure modes and recovery | A2 why_it_matters: 'old slot replaces the baseline and discards its timer'; fix requires a test that creates an older pending wake, retries, reloads state and verifies the timer survives | MET | Addresses failure modes and recovery | Q2: accepted resend versus failed resend with unchanged event id (pending.py:175, 349-358, 389); Q3: 'If Task 12 takes the blocked branch, inbox_new is never added' |
| RISK-4 | Considers external dependencies and their failure scenarios | NOT MET | Considers external dependencies and their failure scenarios | No evidence found - re-searched A1 to A3 and fixed_checks for external-call failure analysis (gh reads, discovery, contract reads). The findings are about internal row sources; fixed_checks only give verdicts on F2, F8 and F9 without analysing a failure scenario. | MET | Considers external dependencies and their failure scenarios | Q6: gh call not audited by static check (VERBS lacks gh, probes.py not scanned); F9 planted-orca test; F2 PR_LIST_LIMIT exact-limit result unscanned |
| RISK-5 | Includes monitoring or validation mechanism for risk detection | MET | Includes monitoring or validation mechanism | A2 fix requires 'delivery-level tests ... reload state, and verify the original timer or silent admission survives'; A3 fix 'test those updates separately' | MET | Includes monitoring or validation mechanism | Q6 fix: 'a self-test showing the check fails on a gh list outside the template'; Q2 fix names a delivery-level assertion; Q9 date search |
| Subtotal |  | 3/5 |  |  | 4/5 |  |  |

### Invariant & Edge Case Coverage (5 criteria)

| Criterion | Meaning | variant-1-original verdict | variant-1-original claim | variant-1-original evidence | variant-2-original verdict | variant-2-original claim | variant-2-original evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| INV-1 | Addresses boundary conditions for collections (empty, single-element, maximum size) | MET | Addresses collection boundary conditions | A1: 'completed its first scan with no rows, or with no worker rows'; fix: 'an empty old baseline and ... only another row kind' | MET | Addresses collection boundary conditions | Q1: 'about 15 tests that seed d1 and then tick a new d2'; Q4: 'stand-in lists no sources at all on a complete scan'; F2 exact-limit result |
| INV-2 | Handles state variable interactions across component boundaries | MET | Handles state variable interactions across component boundaries | A2: baseline versus snapshot versus older pending slot across changes.py and pending.py (:163-175, :345-362, :389-404) | MET | Handles state variable interactions across component boundaries | Q2: baseline versus old slot snapshot at _accept (pending.py:175, 349-358); Q4: Row and baseline records carry no source field |
| INV-3 | Identifies guard condition gaps (missing validation, unguarded type assumptions) | MET | Identifies guard condition gaps | A1: 'Absence of stored rows does not prove that a source was newly introduced' (guard on stored rows) | MET | Identifies guard condition gaps | Q3: KIND_ORDER.index raises ValueError for an unregistered kind (changes.py:130); Q6: VERBS guard never sees a gh list |
| INV-4 | Covers count divergence scenarios (off-by-one, inclusive/exclusive ranges) | NOT MET | Covers count divergence scenarios | No evidence found - searched A1-A3, F2 and F7 for an off-by-one or inclusive/exclusive range check (e.g. 599/600 s hold, exact limit); only 'above 100 results' unverified is mentioned | MET | Covers count divergence scenarios | F2: 'plan:223 exact-limit result is unscanned' with PR_LIST_LIMIT = 300; Q1 test counts; Q9 line ranges 7/9 versus 164/165 |
| INV-5 | Considers interaction effects when features or components combine | MET | Considers interaction effects when components combine | A3: Task 7 count/delivery progress contradicts the new state-protection sentence; A2: hold interacting with pending retries | MET | Considers interaction effects when components combine | Q3: Task 5 exemption interacts with Tasks 11/12 KIND_ORDER additions; Q8: new start read versus WORKER-CONTRACT.md:165/167 per-wake read |
| Subtotal |  | 4/5 |  |  | 5/5 |  |  |

### Qualitative summary and combined scores

| Candidate | Total MET | Denominator | Qualitative | Quantitative | Combined |
| --- | --- | --- | --- | --- | --- |
| variant-1-original | 24 | 30 | 0.80000000000000004 | 0.62333300000000003 | 0.71166649999999998 |
| variant-2-original | 27 | 30 | 0.90000000000000002 | 0.92419600000000002 | 0.91209800000000008 |

### Edge Case Floor Check

| Candidate | Invariant subtotal | Eligible |
| --- | --- | --- |
| variant-1-original | 4/5 | true |
| variant-2-original | 5/5 | true |

Floor suspended: false
Floor warning: None

### Selected base

variant-2-original
<!-- END VALIDATED SCORING -->

## Position-Bias Mitigation

Two independent evaluators scored every criterion for both cards: pass 1 in input order, pass 2 in reverse. They disagreed on 6 criterion-card pairs (variant 1: CORR-3, STR-5, CLR-2, RISK-4; variant 2: CORR-1, STR-5). Each was re-evaluated with both passes' evidence side by side (reconciliation rows in `scoring-record.json`). Final verdicts: variant 1 CORR-3, STR-5 and RISK-4 NOT MET (pass 1 had them MET) and CLR-2 MET (pass 1 had it NOT MET); variant 2 CORR-1 NOT MET (pass 1 MET) and STR-5 MET (pass 1 NOT MET). No MET row uses the no-evidence phrase.

## Combined Scoring

| Candidate | quant (0.50) | qual /30 (0.50) | combined | eligible |
|-----------|--------------|-----------------|----------|----------|
| variant-2-original | 0.924196 | 27 = 0.9000 | 0.912098 | yes (invariant 5/5) |
| variant-1-original | 0.623333 | 24 = 0.8000 | 0.711666 | yes (invariant 4/5) |

Margin 0.200432, above the 5% tiebreaker band: no tiebreaker applied. Edge case floor: not suspended. `candidate-inputs.json` was written before either evaluator started.

## Selected Base: variant-2-original (reviewer 2, qa lens, opus class)

**Rationale.** It raised 9 of the 10 findings the debate carried (against 3 of 10), including the two that fail without any judgement call (Q1 four more test files, Q3 a certain ValueError), and its blind calibration was 0.89 against 0.85. It missed only A3, the Task 7 contradiction, and graded F10 fixed.

**Strengths to preserve (base):** Q1, Q3, Q5 to Q9; its `fixed_checks` list; the `inferred` section.

**Strengths to incorporate from variant 1:** A3 (regraded to Blocking (Decision)), A1's empty-baseline framing merged with Q4, A2's accepted-resend trace merged with Q2. **Regrades to apply:** Q4 from Medium to Blocking (Decision) as part of F1; Q1 stays Blocking (Missing) per the advocates; Q2 narrowed; Q10 moved out of the plan findings. **New from the invariant probe:** INV-002 (HIGH, folded into F2 as a FIX), INV-001, 003, 004, 006, 009, 011 (Medium), INV-005, 007, 008, 010, 012 (Low).
