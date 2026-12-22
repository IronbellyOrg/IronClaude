# Base Selection (UC-1 plan review, issue 821 stage 2)

## Quantitative Scoring (50% weight)

Source requirements for RC: the 15 findings of the Tier 1 card (each card was assigned about half of them). Metrics computed by `/tmp/w13s2_quant.py` (SR counts concrete markers against vague words; IC, DC by reading: no internal contradiction, every internal finding id resolves; SC counts H2 sections).

| Metric | Weight | variant-1 | variant-2 |
|--------|--------|-----------|-----------|
| RC requirement coverage (8 of 15 findings ruled on each) | 0.30 | 0.5333 | 0.5333 |
| IC internal consistency | 0.25 | 1.0000 | 1.0000 |
| SR specificity ratio (59 / 0 and 130 / 0 concrete / vague markers) | 0.15 | 1.0000 | 1.0000 |
| DC dependency completeness | 0.15 | 1.0000 | 1.0000 |
| SC section coverage (4 and 4 H2 sections) | 0.15 | 1.0000 | 1.0000 |
| quant_score | | 0.8600 | 0.8600 |

## Qualitative Scoring (50% weight): additive binary rubric

Two evaluator passes (input order, reverse order), 30 stable criterion IDs per variant. Reconciliation rows exist for the three disagreeing criteria (variant-1: CLR-4, RISK-5; variant-2: RISK-3), each finally NOT MET (see `reconciliation.json`). The authoritative scoring cells are in the validated block below.

<!-- BEGIN VALIDATED SCORING -->
## Validated qualitative scoring

### Completeness (5 criteria)

| Criterion | Meaning | variant-1 verdict | variant-1 claim | variant-1 evidence | variant-2 verdict | variant-2 claim | variant-2 evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| COMP-1 | Covers all explicit requirements from source input | MET | COMP-1 (covers all explicit requirements of the brief) is met in variant-1. | Disagreements section rules on every assigned finding: F-01, F-03, F-04, F-05, F-08, F-10, F-11, F-14; and adds a defect beyond the card, R1-F5 (Task 2's retry-allowance check cannot pass, record.py:787). | MET | COMP-1 (covers all explicit requirements of the brief) is met in variant-2. | Disagreements section rules on every assigned finding: F-02, F-06, F-07, F-09, F-12, F-13, F-15; and adds defects beyond the card: R2-F2 (D-14 coverage gap) and R2-F3 (test_dispatch.py missing from Task 1's list). |
| COMP-2 | Addresses edge cases and failure scenarios | MET | COMP-2 (edge cases and failure scenarios) is met in variant-1. | R1-F2: "Between those tasks, a returning issue looks new and can start a second session"; R1-F3: "Task 4 can immediately delete a newly compacted 400-day-old launch guard when the store remains oversized." | MET | COMP-2 (edge cases and failure scenarios) is met in variant-2. | R2-F1: "seeds tombstone 600 at the limit plus 1 byte and runs with a complete, empty discovery read. Compaction turns 600 into a row straight away"; Checked and sound: "the trim brings the store under the limit before compaction runs, or the tombstone's issue is still discovered." |
| COMP-3 | Includes dependencies and prerequisites | MET | COMP-3 (dependencies and prerequisites) is met in variant-1. | R1-F2: "Task 6 starts saving compact rows before Task 7 teaches the launch check to read them ... reversing that dependency removes the unsafe intermediate state", citing plan:127 "Depends on: Task 2, Task 6". | MET | COMP-3 (dependencies and prerequisites) is met in variant-2. | Checked and sound: "The `Depends on:` chains are correct"; F-12: "Task 11 does depend on Task 3, though only through Task 4 (plan:185, :81)"; "The brainstorm and design handoff files exist". |
| COMP-4 | Defines success/completion criteria | NOT MET | COMP-4 (defines success or completion criteria) is not met in variant-1. | No evidence found - searched Findings, Checked and sound, Disagreements, closing note. Findings say checks cannot pass (R1-F1, R1-F5) but the card states no check that would show a fix works; calibration notes: "R1-F1, R1-F4 and R1-F5 name the problem without a concrete fix." | NOT MET | COMP-4 (defines success or completion criteria) is not met in variant-2. | No evidence found - searched Findings, Checked and sound, Disagreements. The card reviews the plan's gates ("The final gates are named (plan:25, :194)") but states no check that would show its findings fixed; calibration: "no finding names a concrete success check." |
| COMP-5 | Specifies what is explicitly out of scope | MET | COMP-5 (states what is out of scope or unchecked) is met in variant-1. | Closing line: "No commands or tests ran, and no files changed. Runtime results remain unchecked." | MET | COMP-5 (states what is out of scope or unchecked) is met in variant-2. | "Not checked by this reviewer: whether `validate` accepts a claimed entry whose `consumed_at` is later than its `updated_at`, which Task 3 day-cap test needs." |
| Subtotal |  | 4/5 |  |  | 4/5 |  |  |

### Correctness (5 criteria)

| Criterion | Meaning | variant-1 verdict | variant-1 claim | variant-1 evidence | variant-2 verdict | variant-2 claim | variant-2 evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| CORR-1 | No factual errors or hallucinated claims | MET | CORR-1 (no factual errors) is met in variant-1. | Spot-checked: record.py:787 reads "if entry is None or entry.state != \\"unknown\\" or entry.retry_at is not None" against plan Task 2 AC "After ... mark_retry_closed on an issue that has a row, the issue has an entry" (R1-F5 holds); plan:127 "Depends on: Task 2, Task 6", plan:68 "since=entry.updated_at", plan:85 "now - row.since", source.md:25 and :36 all match the quotes. | MET | CORR-1 (no factual errors) is met in variant-2. | Spot-checked: plan:41 pytest list omits tests/issue_watch/test_dispatch.py (R2-F3 holds); source.md:49 holds "Only `reset_entry` removes `abandoned`/`unknown`" with (D-14); test_cycle.py:6338-6339 seed at _PENDING_AT and claim at +1 minute (F-06 holds); test lines :10601, :10616, :10634, :10751, :10843, :10864 are real tests. |
| CORR-2 | Technical approaches are feasible with stated constraints | MET | CORR-2 (feasibility of the technical approach under stated constraints) is met in variant-1. | R1-F1: "The acceptance check cannot pass as written"; R1-F5: "Meeting this check would require weakening the retry guard or correcting the check"; R1-F2 proposes a feasible fix: "reversing that dependency". | MET | CORR-2 (feasibility of the technical approach under stated constraints) is met in variant-2. | R2-F1: "That cannot hold for `test_a_protected_only_store_over_the_limit_warns_and_exits_as_before__w13`"; Checked and sound: "build `StoreDoc` with keyword arguments, so a new last field with a default does not break them." |
| CORR-3 | Terminology used consistently and accurately throughout | MET | CORR-3 (consistent terminology) is met in variant-1. | Uses "compact row", "tombstone", "launch guard", "discovery" with the same meaning across R1-F1 to R1-F5 and the Disagreements section; grades use one scale (Blocking (Category), Medium, Note). | MET | CORR-3 (consistent terminology) is met in variant-2. | Uses "row", "tombstone", "entries", "compaction", "trim" with the same meaning across R2-F1, R2-F2 and the Checked-and-sound list; grades use one scale (Blocking (Category), Medium, Note). |
| CORR-4 | No internal contradictions (cross-validated with quantitative IC metric) | MET | CORR-4 (no internal contradictions) is met in variant-1. | Disagreements regrades match the findings: "F-03, regrade to Blocking (Safety)" = R1-F2; "F-04 ... Blocking (Safety)" = R1-F3; "F-05 ... Blocking (Missing)" = R1-F4. Checked-and-sound "Restoring rows before candidate examination covers the normal launch path" does not conflict with the task-order finding. | MET | CORR-4 (no internal contradictions) is met in variant-2. | R2-F1 "it is the same defect as card F-01" agrees with its Blocking grade; F-15 "regrade to Medium" matches its stated reason; the Checked-and-sound green-test list excludes the one test R2-F1 says fails. |
| CORR-5 | Claims supported by evidence or rationale within the document | MET | CORR-5 (claims supported by evidence) is met in variant-1. | Every finding R1-F1 to R1-F5 ends with "Citations:" giving file:line and a quote, e.g. R1-F3: "TASK-WF-...md:68, \\"since=entry.updated_at\\"; :85, \\"now - row.since\\"". | MET | CORR-5 (claims supported by evidence) is met in variant-2. | Each finding carries "Citations:", e.g. R2-F2: "source.md:49; plan:68, :85, :189 ... docs/designs/issue-watcher.md:486, :125"; F-02 lists test_record.py:46-55, :185, :205 and more. |
| Subtotal |  | 5/5 |  |  | 5/5 |  |  |

### Structure (5 criteria)

| Criterion | Meaning | variant-1 verdict | variant-1 claim | variant-1 evidence | variant-2 verdict | variant-2 claim | variant-2 evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| STR-1 | Logical section ordering (prerequisites before dependents) | MET | STR-1 (logical section ordering) is met in variant-1. | Order: header (reviewer, persona, verdict) -&gt; ## Findings -&gt; ## Checked and sound -&gt; ## Disagreements with the Tier 1 card -&gt; scope note -&gt; ## Calibration. | MET | STR-1 (logical section ordering) is met in variant-2. | Order: header (reviewer, persona, verdict) -&gt; ## Findings -&gt; ## Checked and sound -&gt; ## Disagreements with the Tier 1 card -&gt; not-checked note -&gt; ## Calibration. |
| STR-2 | Consistent hierarchy depth (no orphaned subsections) | MET | STR-2 (consistent hierarchy, no orphaned subsections) is met in variant-1. | All sections are level-2 headings (## Findings, ## Checked and sound, ## Disagreements with the Tier 1 card, ## Calibration) with flat bullet lists; no orphan subsection. | MET | STR-2 (consistent hierarchy, no orphaned subsections) is met in variant-2. | All sections are level-2 headings with flat bullet lists; no orphan subsection. |
| STR-3 | Clear separation of concerns between sections | MET | STR-3 (separation of concerns) is met in variant-1. | New defects are in ## Findings, verified-sound items in ## Checked and sound, rulings on card findings in ## Disagreements with the Tier 1 card. | MET | STR-3 (separation of concerns) is met in variant-2. | New defects in ## Findings, verified items in ## Checked and sound, rulings on card findings in ## Disagreements with the Tier 1 card. |
| STR-4 | Navigation aids present (table of contents, cross-references, or index) | MET | STR-4 (navigation aids or cross-references) is met in variant-1. | Stable IDs R1-F1 to R1-F5 and card IDs F-01 to F-14 in the Disagreements section, plus file:line cross-references in every Citations field. | MET | STR-4 (navigation aids or cross-references) is met in variant-2. | IDs R2-F1 to R2-F3, card IDs F-02 to F-15, explicit cross-reference "it is the same defect as card F-01", and file:line references throughout. |
| STR-5 | Follows conventions of the artifact type | MET | STR-5 (follows the review-card conventions) is met in variant-1. | Header fields reviewer/persona/model_class/verdict; findings in the form "R1-F1; Blocking (Decision); &lt;text&gt;. Citations: ..."; the three required sections. | MET | STR-5 (follows the review-card conventions) is met in variant-2. | Header fields reviewer/persona/model_class/verdict; findings in the form "R2-F1; Blocking (Decision); &lt;text&gt; Citations: ..."; the three required sections. |
| Subtotal |  | 5/5 |  |  | 5/5 |  |  |

### Clarity (5 criteria)

| Criterion | Meaning | variant-1 verdict | variant-1 claim | variant-1 evidence | variant-2 verdict | variant-2 claim | variant-2 evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| CLR-1 | Unambiguous language (no "should consider", "might", "as appropriate") | MET | CLR-1 (unambiguous language) is met in variant-1. | Direct statements: "The acceptance check cannot pass as written", "neither compact-row kind can satisfy it"; no "should consider", "might" or "as appropriate" found in the card. | MET | CLR-1 (unambiguous language) is met in variant-2. | Direct statements: "That cannot hold", "both fail", "no task names this test for an update"; no "should consider", "might" or "as appropriate" found. |
| CLR-2 | Concrete rather than abstract (specific actions, not general principles) | MET | CLR-2 (concrete rather than abstract) is met in variant-1. | R1-F3 names the exact case: "a newly compacted 400-day-old launch guard when the store remains oversized"; R1-F1 names the assertions "assert saved &gt; record.STORE_SIZE_LIMIT" and "entries == before". | MET | CLR-2 (concrete rather than abstract) is met in variant-2. | R2-F3: "`tests/issue_watch/test_dispatch.py` is not in the list"; F-06: "`_claimed_run` makes the claim at `_PENDING_AT` plus 1 minute (test_cycle.py:6338-6339)". |
| CLR-3 | Each section has a clear purpose statement or can be summarized in one sentence | MET | CLR-3 (each section has a clear purpose) is met in variant-1. | Section titles state purpose: "Findings", "Checked and sound", "Disagreements with the Tier 1 card", "Calibration"; each can be summarized in one sentence. | MET | CLR-3 (each section has a clear purpose) is met in variant-2. | Section titles state purpose: "Findings", "Checked and sound", "Disagreements with the Tier 1 card", "Calibration". |
| CLR-4 | Acronyms and domain terms defined on first use | NOT MET | Acronyms and domain terms defined on first use is not met in variant-1 after re-evaluating both passes | NOT MET. Pass 2 credits that the card uses no acronyms. Pass 1 found plan terms used without definition: 'seeded tombstone' (R1-F1), 'compact rows' (R1-F2) and 'retry allowance' (R1-F5) appear with no gloss on first use. The criterion covers domain terms as well as acronyms, and variant-2 is held to the same reading (NOT MET in both of its passes for 'PR 1611', 'REQ-821001', 'D-14'). | NOT MET | CLR-4 (acronyms and domain terms defined on first use) is not met in variant-2. | No evidence found - searched Findings and Disagreements. "PR 1611" (R2-F1), "REQ-821001" and "decision D-14" (R2-F2) and "tombstone" are used without definition. |
| CLR-5 | Actionable next steps or decision points clearly identified | MET | CLR-5 (actionable next steps or decision points identified) is met in variant-1. | Grades mark decisions: "R1-F1; Blocking (Decision)", "R1-F5; Blocking (Decision) ... would require weakening the retry guard or correcting the check"; R1-F2 gives the action "reversing that dependency". | MET | CLR-5 (actionable next steps or decision points identified) is met in variant-2. | "R2-F1; Blocking (Decision)"; F-15: "where the completion record lives is a decision the spec gives to the owner (source.md:20). The plan makes it without saying so"; R2-F2: "never says D-14 is replaced". |
| Subtotal |  | 4/5 |  |  | 4/5 |  |  |

### Risk Coverage (5 criteria)

| Criterion | Meaning | variant-1 verdict | variant-1 claim | variant-1 evidence | variant-2 verdict | variant-2 claim | variant-2 evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| RISK-1 | Identifies at least 3 risks with probability and impact assessment | NOT MET | RISK-1 (at least 3 risks with probability and impact) is not met in variant-1. | No evidence found - searched Findings and Disagreements. R1-F2, R1-F3 and R1-F4 state impacts (second session, deleted launch guard, lost coordinator discovery) but no probability or likelihood for any of them. | NOT MET | RISK-1 (at least 3 risks with probability and impact) is not met in variant-2. | No evidence found - searched Findings and Disagreements. Findings give severity grades but no probability or likelihood, and only R2-F1 states a concrete impact (two failing assertions). |
| RISK-2 | Provides mitigation strategy for each identified risk | NOT MET | RISK-2 (mitigation for each identified risk) is not met in variant-1. | Only R1-F2 gives a mitigation ("reversing that dependency"); R1-F3 and R1-F4 give none, and the calibration notes "R1-F1, R1-F4 and R1-F5 name the problem without a concrete fix." | NOT MET | RISK-2 (mitigation for each identified risk) is not met in variant-2. | No evidence found - searched Findings and Disagreements. R2-F1, R2-F2 and R2-F3 state the gap without a fix; calibration: "no finding names a concrete success check." |
| RISK-3 | Addresses failure modes and recovery procedures | MET | RISK-3 (failure modes and recovery) is met in variant-1. | R1-F2 names the failure mode (state after Task 6 and before Task 7: "a returning issue looks new and can start a second session") and its remedy: "reversing that dependency removes the unsafe intermediate state." | NOT MET | Addresses failure modes and recovery procedures is not met in variant-2 after re-evaluating both passes | NOT MET. R2-F1 gives a failure mode ('the test's saved &gt; LIMIT and entries == before checks both fail') and R2-F3 names a detection backstop ('make test in Task 11 would still catch a break'). Neither is a recovery procedure: no finding says what to do (rewrite the old test, swap the task order). Variant-1 earns the criterion because R1-F2 states a fix ('reversing that dependency removes the unsafe intermediate state'). Searched: Findings, Checked and sound, Disagreements. |
| RISK-4 | Considers external dependencies and their failure scenarios | MET | RISK-4 (external dependencies and their failure scenarios) is met in variant-1. | R1-F3: "A brief absence from discovery can therefore permit another launch"; R1-F4: "absence from discovery does not prove the coordinator has finished the work" (the GitHub discovery read and the coordinator as outside dependencies). | NOT MET | RISK-4 (external dependencies and their failure scenarios) is not met in variant-2. | No evidence found - searched Findings, Checked and sound, Disagreements. Discovery appears only as a test input ("a complete, empty discovery read"), not as a dependency whose failure the card analyses. |
| RISK-5 | Includes monitoring or validation mechanism for risk detection | NOT MET | Includes monitoring or validation mechanism for risk detection is not met in variant-1 after re-evaluating both passes | NOT MET. Pass 2 cites the F-14 ruling ('cannot detect the boundary error') and F-10 ('specify no check'). Both are statements that a check is missing, not a mechanism the card offers. Variant-2 earns this criterion in pass 1 by naming checks that exist ('Task 1's own pytest criterion catches them', 'make test in Task 11 would still catch a break'); variant-1 names none. Searched: Findings, Checked and sound, Disagreements. | MET | RISK-5 (monitoring or validation mechanism for risk detection) is met in variant-2. | R2-F3: "`make test` in Task 11 would still catch a break"; F-02: "Task 1's own pytest criterion catches them"; F-07: "Task 12's criteria (plan:207-210) never check the test-results text." |
| Subtotal |  | 2/5 |  |  | 1/5 |  |  |

### Invariant & Edge Case Coverage (5 criteria)

| Criterion | Meaning | variant-1 verdict | variant-1 claim | variant-1 evidence | variant-2 verdict | variant-2 claim | variant-2 evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| INV-1 | Addresses boundary conditions for collections (empty, single-element, maximum size) | MET | INV-1 (collection boundaries: empty, single, maximum) is met in variant-1. | F-14 ruling: "the unchanged size-test builder has no compactable entry, so it cannot detect the boundary error" (the zero-eligible-entry case at the size limit). | MET | INV-1 (collection boundaries: empty, single, maximum) is met in variant-2. | R2-F1: the test "runs with a complete, empty discovery read" with one tombstone at "the limit plus 1 byte"; F-06: "the 30-day rule compacts nothing in the claimed pair." |
| INV-2 | Handles state variable interactions across component boundaries | MET | INV-2 (state interactions across components) is met in variant-1. | R1-F2: rows saved at the commit point are not read by the launch check (cycle.py:1348 "self.doc.entries.get(n)"); R1-F4: compaction removes claims "from the coordinator's list and file scan". | MET | INV-2 (state interactions across components) is met in variant-2. | R2-F2: "The plan removes tombstones from `entries` through `compact_store` and drops rows through eviction, but never says D-14 is replaced"; Checked and sound: test_discover.py:61 and test_slo_helper.py:119 build `StoreDoc` across packages. |
| INV-3 | Identifies guard condition gaps (missing validation, unguarded type assumptions) | MET | INV-3 (guard condition gaps) is met in variant-1. | R1-F5: the retry guard "entry is None or entry.state != \\"unknown\\"" cannot accept a compact row; R1-F4: "Thirty days of age plus absence from discovery does not prove the coordinator has finished the work." | MET | INV-3 (guard condition gaps) is met in variant-2. | R2-F2: the rule "Only `reset_entry` removes `abandoned`/`unknown`" is bypassed by compaction and eviction with no replacement rule; R2-F3: Task 1's dependency check omits test_dispatch.py. |
| INV-4 | Covers count divergence scenarios (off-by-one, inclusive/exclusive ranges) | MET | INV-4 (count divergence: off-by-one, day cap, counts) is met in variant-1. | Checked and sound: "Moving recent launch times into the saved time list preserves the daily count"; F-14 ruling on the size-threshold boundary error; R1-F3 on the retention clock reaching zero days. | MET | INV-4 (count divergence: off-by-one, day cap, counts) is met in variant-2. | R2-F1: one tombstone "at the limit plus 1 byte" is pushed under the limit by compaction; F-06: "makes the claim at `_PENDING_AT` plus 1 minute ... so the 30-day rule compacts nothing". |
| INV-5 | Considers interaction effects when features or components combine | MET | INV-5 (interaction effects of combined changes) is met in variant-1. | R1-F3: "Task 3 copies the old entry's update time, so Task 4 can immediately delete a newly compacted 400-day-old launch guard"; R1-F1: compacting interacts with the unchanged PR 1611 test. | MET | INV-5 (interaction effects of combined changes) is met in variant-2. | Checked and sound: "In each, the trim brings the store under the limit before compaction runs, or the tombstone's issue is still discovered"; R2-F1: Task 6 compaction combined with the PR 1611 trim test. |
| Subtotal |  | 5/5 |  |  | 5/5 |  |  |

### Qualitative summary and combined scores

| Candidate | Total MET | Denominator | Qualitative | Quantitative | Combined |
| --- | --- | --- | --- | --- | --- |
| variant-1 | 25 | 30 | 0.83333333333333337 | 0.85999999999999999 | 0.84666666666666668 |
| variant-2 | 24 | 30 | 0.80000000000000004 | 0.85999999999999999 | 0.83000000000000007 |

### Edge Case Floor Check

| Candidate | Invariant subtotal | Eligible |
| --- | --- | --- |
| variant-1 | 5/5 | true |
| variant-2 | 5/5 | true |

Floor suspended: false
Floor warning: None

### Selected base

variant-2
<!-- END VALIDATED SCORING -->

## Position-Bias Mitigation

| Criterion | Variant | Pass 1 | Pass 2 | Agreement | Final |
|-----------|---------|--------|--------|-----------|-------|
| CLR-4 | variant-1 | NOT MET | MET | disagree | NOT MET (re-evaluated; plan terms undefined on first use, same reading as variant-2) |
| RISK-5 | variant-1 | NOT MET | MET | disagree | NOT MET (states missing checks, offers no mechanism) |
| RISK-3 | variant-2 | NOT MET | MET | disagree | NOT MET (detection backstop, no recovery step) |

Disagreements found: 3 of 60 criterion-variant pairs. Verdicts changed from pass 2 by re-evaluation: 3 (all to NOT MET); from pass 1: 0.

## Combined Scoring

| Variant | quant (x0.50) | qual (x0.50) | variant_score |
|---------|---------------|--------------|---------------|
| variant-1 | 0.4300 | 0.4167 (25/30) | 0.8467 |
| variant-2 | 0.4300 | 0.4000 (24/30) | 0.8300 |

Margin: 0.0167 (1.7%), below the 0.05 tiebreaker trigger. Both variants meet the invariant floor (5/5 each).

Tiebreaker level 1, debate performance (diff points won in the Step 2 matrix, from the two Round 2 final tables, which agree): variant-1 won C-002, C-003, C-004, C-005, X-001, U-001, U-002 (7); variant-2 won C-006, C-007, C-008, C-009, X-002, X-003, U-003, U-004, U-005 (9); C-001 and S-003 are ties and S-001, S-002 are split. Variant-2 leads by 2 points (22%), which is outside the 5% band, so level 1 decides. Tiebreaker applied: yes (level 1).

## Selected Base: Variant 2 (reviewer 2, opus class, qa lens)

**Selection rationale.** Variant 2 wins on debate performance after a 1.7% score margin. Both cards agree on the one blocking finding. Variant 2 has the better grading discipline (the grade for D-14 and for F-15 were conceded or narrowed under debate; variant 1 conceded three of its four Blocking grades) and the checked negatives (other PR 1611 tests stay green, `StoreDoc` defaults survive).

**Strengths to preserve (variant 2).** The single Blocking finding with the correct fix; the verified list of unnamed schema pins; the confirmation of F-06 and F-07; the sound-list of checked ranges; the gate and dependency checks.

**Strengths to incorporate (variant 1).** R1-F2 and the swap of Tasks 6 and 7 (graded Medium after debate); R1-F3 (eviction clock, Medium); R1-F4 (coordinator list, Medium, with the `status` counts addition); R1-F5 (Task 2 acceptance line names a transition the code refuses, Medium); the F-08 regrade to Medium after variant 1's own concession; the F-14 regrade to Medium.
