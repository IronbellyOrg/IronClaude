# Base Selection Report

Candidates in input order (from `candidate-inputs.json`): `reviewer-1-card` (variant 1, analyzer lens), `reviewer-2-card` (variant 2, qa lens). Each candidate is scored on its card (`variant-N-original.md`) together with its full findings block (`../../panel/cards/reviewer-N.md`).

## Quantitative Scoring (50% weight)

A review card has no formal source requirement ids of its own. **Source requirements for this comparison are defined as 15 topics**: the 11 content-difference topics C-001 to C-011 of `diff-analysis.md` plus the four issue criteria REQ-1298001 to REQ-1298004 (spec `source.md` lines 394-397). A topic counts as covered when the card or its findings block addresses it, whether it upholds, rejects or raises it.

| Metric | Weight | reviewer-1-card | reviewer-2-card |
|--------|--------|-----------------|-----------------|
| requirement_coverage (RC) | 0.30 | 0.600 (9/15) | 0.933 (14/15) |
| internal_consistency (IC) | 0.25 | 1.000 (0 contradictions / 23 claims) | 1.000 (0 contradictions / 17 claims) |
| specificity_ratio (SR) | 0.15 | 0.875 (14 concrete / 16) | 1.000 (7 concrete / 7) |
| dependency_completeness (DC) | 0.15 | 1.000 (1/1) | 1.000 (4/4) |
| section_coverage (SC) | 0.15 | 1.000 (15/15) | 0.933 (14/15) |
| **quant_score** | | **0.86125** | **0.97000** |

Computation details:

- **RC.** reviewer-1-card covers C-001 to C-008 (its F1 to F8) and REQ-1298003 (refs on F1, F2) = 9. It does not address C-009 (matrix completeness), C-010 (Task 29 changed-files gate), C-011 (submission step), REQ-1298001, REQ-1298002 or REQ-1298004. reviewer-2-card covers C-001 to C-007 (its dispositions), C-008 (its F4: "A later task still changes the shared module after the hook tasks"), C-009 (F8), C-010 (F9), C-011 (F10), REQ-1298002 (F5 ref), REQ-1298003 (F9 ref), REQ-1298004 (F10 ref) = 14. Neither addresses REQ-1298001.
- **IC.** Scorable claims: reviewer-1-card = verdict reason, 7 dispositions, 7 checked items, 8 finding claims (the card's F8 line duplicates the block's F8 and counts once) = 23. reviewer-2-card = verdict reason, 7 dispositions, 6 block claims, 3 card lines for F8-F10 whose wording differs from the block = 17. No opposing claims found in either. Considered and not counted: reviewer-2-card F8 has category `missing-requirement` with blocking class Decision (category and blocking class are separate axes, not opposing claims); reviewer-1-card upholds F7 while its claim says the read follows the spec (a note, not an opposing claim). Factual errors (reviewer-1-card F8's spec misreading) are scored under CORR-1, not IC.
- **SR.** Statement units = verdict reason, finding claims and checked items; disposition label lines are excluded for both cards as metadata-like labels (same rule for both). A unit is vague when it holds a hedge from A.1's list (may, might, possibly, should consider, as needed, appropriate, various, etc.). reviewer-1-card: 16 units, vague = F6 ("may be refused", "may need") and F8 ("possibly the hook tests"). reviewer-2-card: 7 units (verdict reason, F1, F4, F5, F8, F9, F10), no hedges.
- **DC.** Dispositions of Tier 1 findings point at the separate Tier 1 card, and `refs` such as REQ-1298003 or INF-019 point at the spec or the review matrix; those are references to other documents and are excluded per A.1. Internal references: reviewer-1-card new finding F8 resolves to its block entry (1/1). reviewer-2-card new findings F8, F9, F10 resolve to block entries and "spans listed in the card" resolves to F8's citations (4/4). `findings_block_ref` (`../panel/cards/reviewer-N.md`) is an external path; it resolves from `artifacts/reflect-pre/adversarial/`, not from this folder, and has the same form in both cards, so it does not change the comparison.
- **SC.** The cards have no H2 headings; sections = top-level card keys plus the single H2 (`## Findings block`) of the findings file. reviewer-1-card: 14 keys + 1 = 15 (it alone has `checked_no_defect`). reviewer-2-card: 13 keys + 1 = 14.
- Formula: quant = 0.30 RC + 0.25 IC + 0.15 SR + 0.15 DC + 0.15 SC. reviewer-1-card = 0.18 + 0.25 + 0.13125 + 0.15 + 0.15 = 0.86125. reviewer-2-card = 0.28 + 0.25 + 0.15 + 0.15 + 0.14 = 0.97.

<!-- BEGIN VALIDATED SCORING -->
## Validated qualitative scoring

### Completeness (5 criteria)

| Criterion | Meaning | reviewer-1-card verdict | reviewer-1-card claim | reviewer-1-card evidence | reviewer-2-card verdict | reviewer-2-card claim | reviewer-2-card evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| COMP-1 | Covers all explicit requirements from source input | NOT MET | Covers all explicit requirements from source input is not met in this candidate | No evidence found for REQ-1298001, REQ-1298002 or REQ-1298004 or for the matrix, changed-files gate and submission topics (C-009, C-010, C-011) - searched card keys findings_from_t1_card, new_findings, checked_no_defect and findings F1-F8; only REQ-1298003 is referenced (F1, F2). | MET | Covers all explicit requirements from source input is met in this candidate | Dispositions for all seven Tier 1 findings F1-F7 with reasons; findings refs REQ-1298002 (F5), REQ-1298003 (F9), REQ-1298004 (F10); F8 cites spec spans 75-201, 206-279, 285-319, 325-349. |
| COMP-2 | Addresses edge cases and failure scenarios | MET | Addresses edge cases and failure scenarios is met in this candidate | F1: live logs in the frozen set mean the unchanged-hash and identical-rerun criteria of Tasks 1, 2 and 4 can fail; F3: a top placement in issue-summary.md breaks the pinned lines 8-10. | MET | Addresses edge cases and failure scenarios is met in this candidate | F1: any selected session that continues changes its hash and blocks the proof; F9: the gate rejects required private working files. |
| COMP-3 | Includes dependencies and prerequisites | MET | Includes dependencies and prerequisites is met in this candidate | F1: blocking Tasks 22, 23 and 27 which depend on Task 4; F8 cites spec 343-345 slice ordering. | MET | Includes dependencies and prerequisites is met in this candidate | F5: the final gate depends on Task 10; F1: blocks the proof and dependent tasks. |
| COMP-4 | Defines success/completion criteria | MET | Defines success/completion criteria is met in this candidate | verdict: FAIL with the stated reason slice 0 hash checks (Tasks 1, 2, 4) can fail; checked_no_defect lists the criteria verified as met, e.g. helper-size 9,597 under 9,600. | MET | Defines success/completion criteria is met in this candidate | Reconciled MET: comparing both passes, F10's claim states the three conditions that complete the submission requirement and F4 states the final hook-only commit needed for one-revert removal; these are explicit completion criteria even though the verdict line lists failures. |
| COMP-5 | Specifies what is explicitly out of scope | NOT MET | Specifies what is explicitly out of scope is not met in this candidate | No evidence found - searched all card keys and findings F1-F8 for a statement of what the review did not cover; checked_no_defect lists what was checked, not what was excluded. | NOT MET | Specifies what is explicitly out of scope is not met in this candidate | No evidence found - searched card keys and findings F1-F10 for what the review did not cover; F7's rejection concerns the plan's scope, not the review's. |
| Subtotal |  | 3/5 |  |  | 4/5 |  |  |

### Correctness (5 criteria)

| Criterion | Meaning | reviewer-1-card verdict | reviewer-1-card claim | reviewer-1-card evidence | reviewer-2-card verdict | reviewer-2-card claim | reviewer-2-card evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| CORR-1 | No factual errors or hallucinated claims | NOT MET | No factual errors or hallucinated claims is not met in this candidate | F8 claims the spec puts the constants before B's fixture (source.md:343-345), but spec line 345 says slice 0 comes before the final constants and before B's fixture; the V1 advocate conceded this misreading (round2-variant-1 line 14). | MET | No factual errors or hallucinated claims is met in this candidate | Spot-checked claims hold: F9 matches plan line 403 (every changed path is in the list above or is the task package); F1 matches plan lines 34, 51, 74; F10 matches plan line 412 Covers REQ-1298004 for a text-only task; the INF-003 and INF-006 mapping errors F8 names were confirmed by the other advocate (round2-variant-1 line 26). |
| CORR-2 | Technical approaches are feasible with stated constraints | NOT MET | Technical approaches are feasible with stated constraints is not met in this candidate | Reconciled NOT MET: comparing both passes, F6's workaround addresses a refusal the card marks unverified and the debate dropped (round2-variant-1 line 15, spec line 304 restricts only the probe), so it is not an approach to a stated constraint; no other technical approach appears in the card or findings. | MET | Technical approaches are feasible with stated constraints is met in this candidate | F1 states the missing approach, no stable-byte snapshot is defined, which the other advocate called the best statement of the repair (round2-variant-1 line 79). |
| CORR-3 | Terminology used consistently and accurately throughout | NOT MET | Terminology used consistently and accurately throughout is not met in this candidate | Severity vocabulary differs for the same finding: card says F2: upheld (medium) and F8 ... Medium, while the findings block gives severity MAJOR for F2 and F8. | MET | Terminology used consistently and accurately throughout is met in this candidate | Card and findings block use the same severity terms (MAJOR, MINOR) and blocking classes (Decision, Missing) for each finding. |
| CORR-4 | No internal contradictions (cross-validated with quantitative IC metric) | MET | No internal contradictions is met in this candidate | Verdict reason names only the F1 hash checks and F1 is the only blocking:true finding; F4 and F8 both say the hook is not last and alone. No opposing claims found (IC = 1.0). | MET | No internal contradictions is met in this candidate | The verdict's five reasons match the five blocking findings F1, F4, F8, F9, F10; no opposing claims found (IC = 1.0). |
| CORR-5 | Claims supported by evidence or rationale within the document | NOT MET | Claims supported by evidence or rationale within the document is not met in this candidate | Reconciled NOT MET: comparing pass 1 (citations exist) with pass 2 (two claims unsupported), the cited span source.md 343-345 contradicts F8 (spec 345 orders slice 0 before both constants and fixture) and F6 has no supporting evidence by its own wording; citations present are not support. | MET | Claims supported by evidence or rationale within the document is met in this candidate | Each finding cites plan or spec lines, e.g. F10 cites plan 406-417 and source.md 397, which states REQ-1298004. |
| Subtotal |  | 1/5 |  |  | 5/5 |  |  |

### Structure (5 criteria)

| Criterion | Meaning | reviewer-1-card verdict | reviewer-1-card claim | reviewer-1-card evidence | reviewer-2-card verdict | reviewer-2-card claim | reviewer-2-card evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| STR-1 | Logical section ordering (prerequisites before dependents) | MET | Logical section ordering is met in this candidate | Order: identity header, verdict, findings_from_t1_card, new_findings, checked_no_defect, self-report, calibration; earlier-card dispositions precede new findings. | MET | Logical section ordering is met in this candidate | Order: identity header, verdict, t1_findings_dispositions, new_findings, self-report, findings block, calibration. |
| STR-2 | Consistent hierarchy depth (no orphaned subsections) | MET | Consistent hierarchy depth is met in this candidate | Two-level YAML hierarchy throughout (key then F-id entries); findings block has one H2, Findings block. | MET | Consistent hierarchy depth is met in this candidate | Two-level YAML hierarchy throughout; findings block has one H2, Findings block. |
| STR-3 | Clear separation of concerns between sections | MET | Clear separation of concerns between sections is met in this candidate | Separate keys for findings_from_t1_card, new_findings and checked_no_defect. | MET | Clear separation of concerns between sections is met in this candidate | Separate keys t1_findings_dispositions and new_findings. |
| STR-4 | Navigation aids present (table of contents, cross-references, or index) | MET | Navigation aids present is met in this candidate | findings_block_ref: ../panel/cards/reviewer-1.md cross-references the full findings; finding ids F1-F8 link card lines to block entries. | MET | Navigation aids present is met in this candidate | findings_block_ref: ../panel/cards/reviewer-2.md; card F8 says spans listed in the card, pointing to F8's citations. |
| STR-5 | Follows conventions of the artifact type | MET | Follows conventions of the artifact type is met in this candidate | Follows the reviewer-card form: reviewer, persona, model_class, model, model_observed, mode, verdict, dispositions, new_findings, reviewer_model_self_report, findings_block_ref, calibration; findings in a findings-v2 JSONL block. | MET | Follows conventions of the artifact type is met in this candidate | Follows the reviewer-card form: identity fields, verdict, dispositions, new_findings, self-report, findings_block_ref, calibration; findings-v2 JSONL entries with id, severity, blocking, category, lens, claim, refs, citations. |
| Subtotal |  | 5/5 |  |  | 5/5 |  |  |

### Clarity (5 criteria)

| Criterion | Meaning | reviewer-1-card verdict | reviewer-1-card claim | reviewer-1-card evidence | reviewer-2-card verdict | reviewer-2-card claim | reviewer-2-card evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| CLR-1 | Unambiguous language (no "should consider", "might", "as appropriate") | NOT MET | Unambiguous language is not met in this candidate | Hedged language: F6 says verification commands may be refused and the executor may need to run the tests by directory; F8 says possibly the hook tests. | MET | Unambiguous language is met in this candidate | No hedges (might, may, possibly, as appropriate) in card or findings claims; F10: No step requires the owner's typed go. |
| CLR-2 | Concrete rather than abstract (specific actions, not general principles) | MET | Concrete rather than abstract is met in this candidate | checked_no_defect: helper-size arithmetic (9,486 + 2 + 109 = 9,597, under 9,600); WC-20 pins at tests/skills/test_worker_contract.py:334-336. | MET | Concrete rather than abstract is met in this candidate | F9: Task 29 requires every changed path to be on the allowed list; F10: Task 30 only writes the pull request text. |
| CLR-3 | Each section has a clear purpose statement or can be summarized in one sentence | MET | Each section has a clear purpose is met in this candidate | Key names state each section's purpose: findings_from_t1_card, new_findings, checked_no_defect. | MET | Each section has a clear purpose is met in this candidate | Key names state purpose: t1_findings_dispositions, new_findings. |
| CLR-4 | Acronyms and domain terms defined on first use | NOT MET | Acronyms and domain terms defined on first use is not met in this candidate | Undefined terms on first use: WC-20 pins, slice C, B's fixture, blocking Decision - searched card and findings block for definitions. | NOT MET | Acronyms and domain terms defined on first use is not met in this candidate | Undefined on first use: INF-019 (F4 refs), blocking (Decision) and (Missing) classes - searched card and findings block. |
| CLR-5 | Actionable next steps or decision points clearly identified | MET | Actionable next steps or decision points clearly identified is met in this candidate | F1: upheld (blocking, Decision) marks the decision point; F6 names an action, run the tests by directory. | MET | Actionable next steps or decision points clearly identified is met in this candidate | Each new finding carries a blocking class (Decision or Missing), and dispositions give a reason, e.g. F2 rejected because existing allowed test files can hold the tests. |
| Subtotal |  | 3/5 |  |  | 4/5 |  |  |

### Risk Coverage (5 criteria)

| Criterion | Meaning | reviewer-1-card verdict | reviewer-1-card claim | reviewer-1-card evidence | reviewer-2-card verdict | reviewer-2-card claim | reviewer-2-card evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| RISK-1 | Identifies at least 3 risks with probability and impact assessment | MET | Identifies at least 3 risks with probability and impact assessment is met in this candidate | Reconciled MET: comparing both passes, each risk (finding) carries an impact grade and a numeric probability (calibration per_finding, e.g. F1 0.80, F6 0.35); in the reviewer-card convention that probability is the likelihood the defect is real, which is the risk probability for a plan review. Eight risks exceed the minimum of 3. | MET | Identifies at least 3 risks with probability and impact assessment is met in this candidate | Reconciled MET: comparing both passes, each risk carries an impact grade and a numeric probability (calibration per_finding, e.g. F1 0.85, F8 0.55); in the reviewer-card convention that is the risk probability for a plan review. Six risks exceed the minimum of 3. |
| RISK-2 | Provides mitigation strategy for each identified risk | NOT MET | Provides mitigation strategy for each identified risk is not met in this candidate | No mitigation given for F1, F3, F4, F5, F7 or F8 - searched findings block claims; only F6 suggests a workaround. | NOT MET | Provides mitigation strategy for each identified risk is not met in this candidate | No mitigation given for F4, F5, F8, F9 or F10 - searched findings block claims; F1 only names the missing snapshot. |
| RISK-3 | Addresses failure modes and recovery procedures | MET | Addresses failure modes and recovery procedures is met in this candidate | F4: the design's promise that the hook is last and alone in its own commit and revertible with one git revert is not carried by the plan (recovery procedure). | MET | Addresses failure modes and recovery procedures is met in this candidate | F4: the final hook-only commit needed for one-revert removal (recovery procedure); F1 failure mode blocks the proof. |
| RISK-4 | Considers external dependencies and their failure scenarios | MET | Considers external dependencies and their failure scenarios is met in this candidate | F1: logs of other live sessions under ~/.claude/projects change while frozen; F6: launch guard refusal. | MET | Considers external dependencies and their failure scenarios is met in this candidate | F1: any selected session that continues (external writer) changes its hash; F10: owner's typed go, monitored submission and returned URL. |
| RISK-5 | Includes monitoring or validation mechanism for risk detection | MET | Includes monitoring or validation mechanism for risk detection is met in this candidate | checked_no_defect lists validations run: 35-path count, helper-size arithmetic, WC-20 pins, test_launch_prompt_handoff.py:240-243. | MET | Includes monitoring or validation mechanism for risk detection is met in this candidate | F9: lacks an explicit staged-file inventory check; F10: no step verifies the returned URL. |
| Subtotal |  | 4/5 |  |  | 4/5 |  |  |

### Invariant & Edge Case Coverage (5 criteria)

| Criterion | Meaning | reviewer-1-card verdict | reviewer-1-card claim | reviewer-1-card evidence | reviewer-2-card verdict | reviewer-2-card claim | reviewer-2-card evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| INV-1 | Addresses boundary conditions for collections (empty, single-element, maximum size) | MET | Addresses boundary conditions for collections is met in this candidate | checked_no_defect: helper-size 9,597 under 9,600 (maximum size bound); F1: the 50 most recently modified logs. | NOT MET | Addresses boundary conditions for collections is not met in this candidate | No evidence found - searched findings F1-F10 for empty, single or maximum-size collection cases; F8's 26-entry matrix is about inventory completeness, not a boundary. |
| INV-2 | Handles state variable interactions across component boundaries | MET | Handles state variable interactions across component boundaries is met in this candidate | F1: log state written by other sessions crosses the Task 1 freeze and the Task 2 and 4 hash checks. | MET | Handles state variable interactions across component boundaries is met in this candidate | F1: the proof freezes names and hashes but rereads live originals (state crosses the freeze and the later check). |
| INV-3 | Identifies guard condition gaps (missing validation, unguarded type assumptions) | MET | Identifies guard condition gaps is met in this candidate | F2: natural test files are not on the 35-path allowed list that Task 29 enforces; F3: test_issue_estimate_claim_wiring.py pins lines 8-10. | MET | Identifies guard condition gaps is met in this candidate | F9: omits an explicit staged-file inventory check; F10: no step verifies the returned URL. |
| INV-4 | Covers count divergence scenarios (off-by-one, inclusive/exclusive ranges) | MET | Covers count divergence scenarios is met in this candidate | checked_no_defect: the 35-path allowed list count and 9,486 + 2 + 109 = 9,597, under 9,600 (exclusive bound). | NOT MET | Covers count divergence scenarios is not met in this candidate | Reconciled NOT MET: comparing both passes, F8's point is inventory completeness of the review instrument (the debate classed it a review-quality note, round2-variant-2 line 34), not an off-by-one or inclusive/exclusive range in the plan; the real count divergence (commit count, INV-009 in invariant-probe.md) is not raised. |
| INV-5 | Considers interaction effects when features or components combine | MET | Considers interaction effects when features or components combine is met in this candidate | F8: Task 27 edits ask_format.py and possibly the hook tests after the hook tasks, so slice C cannot be last and alone. | MET | Considers interaction effects when features or components combine is met in this candidate | F4: a later task still changes the shared module after the hook tasks; F9: earlier tasks' required files collide with the final gate. |
| Subtotal |  | 5/5 |  |  | 3/5 |  |  |

### Qualitative summary and combined scores

| Candidate | Total MET | Denominator | Qualitative | Quantitative | Combined |
| --- | --- | --- | --- | --- | --- |
| reviewer-1-card | 21 | 30 | 0.69999999999999996 | 0.86125000000000007 | 0.78062500000000001 |
| reviewer-2-card | 25 | 30 | 0.83333333333333337 | 0.97000000000000008 | 0.90166666666666673 |

### Edge Case Floor Check

| Candidate | Invariant subtotal | Eligible |
| --- | --- | --- |
| reviewer-1-card | 5/5 | true |
| reviewer-2-card | 3/5 | true |

Floor suspended: false
Floor warning: None

### Selected base

reviewer-2-card
<!-- END VALIDATED SCORING -->

## Position-Bias Mitigation

Pass 1 evaluated the candidates in input order (reviewer-1-card, then reviewer-2-card); pass 2 in reverse order (reviewer-2-card, then reviewer-1-card). Both passes hold all 30 stable ids for each candidate in `scoring-record.json`; every disagreement has a reconciliation row that cites both passes' evidence exactly.

| Criterion | Variant | Pass 1 | Pass 2 | Agreement | Final |
|-----------|---------|--------|--------|-----------|-------|
| CORR-2 | reviewer-1-card | MET | NOT MET | DISAGREE | NOT MET: F6's workaround answers a refusal the card marks unverified; spec line 304 restricts only the probe |
| CORR-5 | reviewer-1-card | MET | NOT MET | DISAGREE | NOT MET: cited `source.md` 343-345 does not support F8; line 345 orders slice 0 before both the constants and the fixture |
| RISK-1 | reviewer-1-card | MET | NOT MET | DISAGREE | MET: each finding has an impact grade and a numeric calibrated probability; 8 risks |
| COMP-4 | reviewer-2-card | NOT MET | MET | DISAGREE | MET: F10 states the three conditions that complete REQ-1298004; F4 states the hook-only final commit |
| RISK-1 | reviewer-2-card | MET | NOT MET | DISAGREE | MET: same reasoning as for reviewer-1-card; 6 risks |
| INV-4 | reviewer-2-card | NOT MET | MET | DISAGREE | NOT MET: F8 concerns inventory completeness of the review instrument, not an off-by-one or range bound |

Disagreements re-evaluated: 6 (3 per candidate). The other 54 criterion pairs agreed.
Final verdicts changed relative to pass 1: 3 (reviewer-1-card CORR-2 and CORR-5, MET to NOT MET; reviewer-2-card COMP-4, NOT MET to MET). Relative to pass 2 the other 3 changed (both RISK-1 rows to MET; reviewer-2-card INV-4 to NOT MET).
Effect on totals: reviewer-1-card pass 1 = 23, pass 2 = 20, final = 21; reviewer-2-card pass 1 = 24, pass 2 = 25, final = 25. reviewer-2-card ranks first under pass 1, pass 2 and the final verdicts, so position bias does not decide the selection.

## Combined Scoring

Authoritative scores are in the validated block above. Analysis:

- **Margin**: reviewer-2-card leads by 0.12104 (about 12.1 points on the 0-1 scale; 15.5% of reviewer-1-card's score). This is above the 0.05 threshold of A.4.
- **Tiebreaker applied**: No. For the record, the debate-performance count from the final tables of round 2 (points with a named single winner; splits, combinations and assumption rows not counted): `round2-variant-1.md` gives Variant 1 six points (S-001, S-002, C-001, C-009, C-010, C-011) and Variant 2 ten (C-003, C-004, C-005, C-006, C-007, C-008, X-002, X-003, X-004, X-005); `round2-variant-2.md` gives Variant 1 two (C-009, C-011) and Variant 2 eleven (C-001, C-003, C-004, C-006, C-007, C-008, C-010, X-002, X-003, X-004, X-005). Summed: Variant 1 = 8, Variant 2 = 21. The tiebreaker would also have selected reviewer-2-card.
- **Floor**: both candidates pass the edge case floor (reviewer-1-card 5/5, reviewer-2-card 3/5); no suspension.

## Selection Notes (the selected id is in the validated block)

### Selection Rationale

reviewer-2-card (qa lens) wins on both layers. Quantitatively it covers 14 of the 15 source topics against 9, because only it examines the Task 29 changed-files gate (F9), the submission step (F10) and the review matrix (F8), and it ties to three of the four issue criteria by id. Qualitatively it scores 25/30 against 21/30; the gap is in Correctness (5 against 1). reviewer-1-card's F8 rests on a spec reading that `source.md` line 345 does not support (its own advocate conceded it, `round2-variant-1.md` line 14), its F6 is self-described as unverified and was dropped, and its card and findings block use two severity vocabularies for the same findings. reviewer-2-card's rejections of Tier 1 findings F3, F6 and F7 were conceded by the other advocate in round 2, and its F2 rejection partly (`round2-variant-1.md` lines 12-16); its F9 matches the text of plan line 403 ("every changed path is in the list above or is the task package").

The debate also shows its limits, which the merge must carry rather than inherit: its F8 was conceded as a review-instrument note, not a plan blocker (`round2-variant-2.md` line 34); its F10 was downgraded to MINOR because the launch prompt owns the submission (line 46); and its F1 is narrower than reviewer-1-card's dependency chain. reviewer-1-card is stronger on invariants (5/5 against 3/5), chiefly through its checked-without-defect list.

### Strengths to Preserve from Base

1. Reason-bearing dispositions of every Tier 1 finding (F2, F3, F6, F7 rejected with a stated reason), which the debate upheld.
2. F4 graded blocking (Missing): both advocates converged on it in round 2.
3. F9, the Task 29 all-changed-paths condition that rejects the required private working files (plan lines 403-404), kept as a separate finding.
4. F1's wording "no stable-byte snapshot is defined", called the best statement of the repair by the other advocate (`round2-variant-1.md` line 79).
5. F10's statement of what completes REQ-1298004 (owner's typed go, monitored submission, URL check), kept as a hand-off note at the debated MINOR grade.

### Strengths to Incorporate from Non-Base Variants

1. From reviewer-1-card, findings block F1: the downstream chain (Tasks 22, 23 and 27 depend on Task 4) and the live-log measurement added in `round2-variant-1.md` line 32.
2. From reviewer-1-card, `checked_no_defect`: the verified non-defects (35-path allowed list count, helper size 9,597 under 9,600, WC-20 pins, plugin copies), which give the invariant coverage the base lacks.
3. From reviewer-1-card, F2 at MINOR: Task 20's criterion runs `tests/sweep/test_report.py`, which is not on the 35-path list (plan lines 259, 262, 363-397).
4. From reviewer-1-card, F5's extra point: Task 28's dependency list omits Task 10 (`round2-variant-1.md` line 34).
5. From reviewer-1-card, F8's sound part only: Task 27 edits slice A and C files after Task 24, as support for a path-based commit split inside F4 (not as a separate ordering finding).
