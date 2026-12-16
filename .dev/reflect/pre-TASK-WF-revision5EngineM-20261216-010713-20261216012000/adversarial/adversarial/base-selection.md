# Base Selection Report

Candidates (original input order, from `candidate-inputs.json`): `variant-1-original` (reviewer card 1, analyzer, 11 findings) and `variant-2-original` (reviewer card 2, qa, 1 finding).

## Quantitative Scoring (50% weight)

Computed by the orchestrator from the card text. Source "requirements": the source has no FR/NFR ids, so section-level topic matching uses the five work groups A-E of `source.md:46-50`.

| Metric | Weight | variant-1-original | variant-2-original |
|--------|--------|--------------------|--------------------|
| requirement_coverage | 0.30 | 0.8 (groups A, B, C, D addressed; E, the final checks, not addressed) | 1.0 ("Spec units audited: 5 work groups", each given a status) |
| internal_consistency | 0.25 | 0.928571 (1 contradiction in 14 scorable claims: F1 graded blocking as an unpassable check, F6 an equally unpassable check graded non-blocking) | 1.0 (no internal contradiction in its claims; its external errors count under correctness) |
| specificity_ratio | 0.15 | 1.0 (15 of 15 substantive statements concrete: every finding cites file:line) | 0.777778 (7 of 9; "the replacement tests are covered" and "Final checks are listed" cite nothing) |
| dependency_completeness | 0.15 | 1.0 (11 of 11 internal F-id references resolve to findings-v2 rows) | 0.5 (1 of 2: "F1" resolves; "the Decision rule" is not defined in the card) |
| section_coverage | 0.15 | 0.333333 (1 H2 of a maximum 3) | 1.0 (3 H2) |
| **quant_score** | | **0.822143** | **0.891667** |

## Qualitative Scoring (50% weight): Additive Binary Rubric

The authoritative qualitative tables, subtotals, floor check, combined scores and selected base are the validated block below, rendered by `validate_scoring.py --render-report` from `scoring-record.json` and checked with `--report`. They are not repeated anywhere else in this file.

<!-- BEGIN VALIDATED SCORING -->
## Validated qualitative scoring

### Completeness (5 criteria)

| Criterion | Meaning | variant-1-original verdict | variant-1-original claim | variant-1-original evidence | variant-2-original verdict | variant-2-original claim | variant-2-original evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| COMP-1 | Covers all explicit requirements from source input | NOT MET | COMP-1 is not met in variant-1-original | Searched the verdict, 'What matches' and F1-F11: no finding or match statement addresses work group E (final checks, source.md:50); groups A-D are addressed. | MET | COMP-1 is met in variant-2-original | Re-evaluated with both passes: 'Spec units audited: 5 work groups (source.md:46-50)' with a status per group. |
| COMP-2 | Addresses edge cases and failure scenarios | MET | COMP-2 is met in variant-1-original | F5 (unreadable Orca list exits 0), F8 (tick check starts a real worker), F9 (red test from Task 1 to Task 8), F10 (ask skipped for time). | NOT MET | COMP-2 is not met in variant-2-original | No edge case or failure scenario beyond the G08 keys; searched Deviations and Adherence summary (unreadable list, unstubbed tick missed, conceded). |
| COMP-3 | Includes dependencies and prerequisites | MET | COMP-3 is met in variant-1-original | F3: 'Task 5 needs Task 7's LEGACY_NET_CREATE ... Task 6 needs Task 1 ... and Task 7 but depends only on Task 3'. | NOT MET | COMP-3 is not met in variant-2-original | No dependency or prerequisite analysis; searched Deviations and Adherence summary. |
| COMP-4 | Defines success/completion criteria | MET | COMP-4 is met in variant-1-original | Verdict line 'two blocking findings, seven non-blocking, two minor' and a blocking boolean on every findings-v2 row. | MET | COMP-4 is met in variant-2-original | 'The task needs to cover the release test's expected fields and the new meaning of its exit status'; blocking flag on F1. |
| COMP-5 | Specifies what is explicitly out of scope | MET | COMP-5 is met in variant-1-original | 'Nothing was run; whether Orca's automations remove &lt;id&gt; works without --json is [INFERRED]'. | MET | COMP-5 is met in variant-2-original | 'The new module-test file is assigned for creation, so its absence before execution is not a finding. No tests, shell or git commands and no live Orca calls were run.' |
| Subtotal |  | 4/5 |  |  | 3/5 |  |  |

### Correctness (5 criteria)

| Criterion | Meaning | variant-1-original verdict | variant-1-original claim | variant-1-original evidence | variant-2-original verdict | variant-2-original claim | variant-2-original evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| CORR-1 | No factual errors or hallucinated claims | NOT MET | CORR-1 is not met in variant-1-original | Re-evaluated with both passes: F4 says Task 8 'misses' the ask-safety-net pin and WORKER-CONTRACT line 165, but plan:126/128 catch-alls cover them (both advocates, Round 1 and 2); F2 'the check cannot be run at Task 2' overstated. | NOT MET | CORR-1 is not met in variant-2-original | 'Fully adherent: 4' and 'The source changes, the new module tests and the replacement tests are covered' are false per R1-F1, F2, F3, F4 (withdrawn by its own advocate). |
| CORR-2 | Technical approaches are feasible with stated constraints | MET | CORR-2 is met in variant-1-original | F1 fix: 'The check should name the longer string' (cannot be combined with --reuse-session), feasible against tests/cli/test_coordinator_standing_interface_doc.py:125. | MET | CORR-2 is met in variant-2-original | The fix (cover the expected fields and exit meaning in Task 12) is feasible against G08:49 and net.py:97-103. |
| CORR-3 | Terminology used consistently and accurately throughout | MET | CORR-3 is met in variant-1-original | Uses 'Task N', 'AC', 'blocking', plan and source names consistently across prose and findings block. | NOT MET | CORR-3 is not met in variant-2-original | 'Drift' is a post-execution taxonomy label used in a pre-execution review and, per both advocates, the wrong label (an inherited coverage gap). |
| CORR-4 | No internal contradictions (cross-validated with quantitative IC metric) | NOT MET | CORR-4 is not met in variant-1-original | F1 graded blocking as an unpassable check while F6, an equally unpassable release check (G08:49), is graded blocking:false; conceded by its own advocate. | MET | CORR-4 is met in variant-2-original | No internal contradiction: one drift group and four adherent groups are counted consistently. |
| CORR-5 | Claims supported by evidence or rationale within the document | MET | CORR-5 is met in variant-1-original | Every finding carries file:line citations with quotes, e.g. F1 coordinator-standing-interface.md:38, F4 test_worker_contract.py:372-387, 7153-7162. | NOT MET | CORR-5 is not met in variant-2-original | The adherence claim for groups A-C cites nothing; only F1 carries citations. |
| Subtotal |  | 3/5 |  |  | 2/5 |  |  |

### Structure (5 criteria)

| Criterion | Meaning | variant-1-original verdict | variant-1-original claim | variant-1-original evidence | variant-2-original verdict | variant-2-original claim | variant-2-original evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| STR-1 | Logical section ordering (prerequisites before dependents) | MET | STR-1 is met in variant-1-original | Order: verdict, what was read, what matches, F1-F11 by task, then the machine findings block. | MET | STR-1 is met in variant-2-original | Order: verdict, Deviations, Adherence summary, findings block. |
| STR-2 | Consistent hierarchy depth (no orphaned subsections) | MET | STR-2 is met in variant-1-original | One H1 title and one H2 'Findings block'; no orphaned subsections. | MET | STR-2 is met in variant-2-original | H1 then three H2 sections; no orphaned subsections. |
| STR-3 | Clear separation of concerns between sections | MET | STR-3 is met in variant-1-original | Prose findings and the findings-v2 JSON block are kept apart; 'What matches' is separate from defects. | MET | STR-3 is met in variant-2-original | Deviations, adherence accounting and the machine block are separate sections. |
| STR-4 | Navigation aids present (table of contents, cross-references, or index) | MET | STR-4 is met in variant-1-original | F-ids cross-reference each prose finding to its findings-v2 row. | MET | STR-4 is met in variant-2-original | 'F1' is cross-referenced from the Adherence summary to the Deviations section and the block. |
| STR-5 | Follows conventions of the artifact type | MET | STR-5 is met in variant-1-original | findings-v2 rows with id, severity, blocking, category, lens reflect-pre and citations: the reviewer-card convention. | MET | STR-5 is met in variant-2-original | findings-v2 row with id, severity, blocking, category, lens reflect-pre and citations. |
| Subtotal |  | 5/5 |  |  | 5/5 |  |  |

### Clarity (5 criteria)

| Criterion | Meaning | variant-1-original verdict | variant-1-original claim | variant-1-original evidence | variant-2-original verdict | variant-2-original claim | variant-2-original evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| CLR-1 | Unambiguous language (no "should consider", "might", "as appropriate") | MET | CLR-1 is met in variant-1-original | No 'should consider', 'might' or 'as appropriate' in the findings; each states what breaks. | MET | CLR-1 is met in variant-2-original | No hedging words in Deviations or Adherence summary. |
| CLR-2 | Concrete rather than abstract (specific actions, not general principles) | MET | CLR-2 is met in variant-1-original | Concrete: 'deleting those entries without editing the tuple raises KeyError at collection' (F4). | MET | CLR-2 is met in variant-2-original | Concrete keys and lines: G08-coordination.md:45-49, net.py:97-103, source.md:39. |
| CLR-3 | Each section has a clear purpose statement or can be summarized in one sentence | MET | CLR-3 is met in variant-1-original | Each F-paragraph is one defect summarisable in one sentence (its findings-v2 claim). | MET | CLR-3 is met in variant-2-original | Each section has one purpose (deviations; adherence count; machine block). |
| CLR-4 | Acronyms and domain terms defined on first use | NOT MET | CLR-4 is not met in variant-1-original | 'AC' (acceptance criteria) and 'spec' are used without definition (F2, F6, F8 claims). | MET | CLR-4 is met in variant-2-original | No undefined acronym; 'spec units' is defined as 'work groups (source.md:46-50)'. |
| CLR-5 | Actionable next steps or decision points clearly identified | MET | CLR-5 is met in variant-1-original | F1 names the string the check should use; F6 names the G08 lines 49-51 to edit. | MET | CLR-5 is met in variant-2-original | 'The task needs to cover the release test's expected fields and the new meaning of its exit status.' |
| Subtotal |  | 4/5 |  |  | 5/5 |  |  |

### Risk Coverage (5 criteria)

| Criterion | Meaning | variant-1-original verdict | variant-1-original claim | variant-1-original evidence | variant-2-original verdict | variant-2-original claim | variant-2-original evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| RISK-1 | Identifies at least 3 risks with probability and impact assessment | NOT MET | RISK-1 is not met in variant-1-original | No finding gives a probability and impact assessment; searched verdict and F1-F11. | NOT MET | RISK-1 is not met in variant-2-original | No probability and impact assessment; searched all sections. |
| RISK-2 | Provides mitigation strategy for each identified risk | NOT MET | RISK-2 is not met in variant-1-original | F3, F9 and F11 give no mitigation; mitigation is not given for each risk. | NOT MET | RISK-2 is not met in variant-2-original | Only one risk with a mitigation; fewer than the required risks. |
| RISK-3 | Addresses failure modes and recovery procedures | MET | RISK-3 is met in variant-1-original | Failure modes: KeyError at collection (F4), a real sweep from an unstubbed tick (F8), an interim red test (F9). | NOT MET | RISK-3 is not met in variant-2-original | Re-evaluated with both passes: One failure mode (release check cannot pass) and no recovery procedure beyond the fix. |
| RISK-4 | Considers external dependencies and their failure scenarios | MET | RISK-4 is met in variant-1-original | F5: Orca list unreadable; header: Orca 'automations remove &lt;id&gt;' without --json is inferred. | NOT MET | RISK-4 is not met in variant-2-original | No external-dependency failure scenario; 'no live Orca calls were run' is a scope note, not an analysis. |
| RISK-5 | Includes monitoring or validation mechanism for risk detection | MET | RISK-5 is met in variant-1-original | 'the second list call catches a failed removal' names the validation mechanism of retire_net. | NOT MET | RISK-5 is not met in variant-2-original | No monitoring or validation mechanism named; searched all sections. |
| Subtotal |  | 3/5 |  |  | 0/5 |  |  |

### Invariant & Edge Case Coverage (5 criteria)

| Criterion | Meaning | variant-1-original verdict | variant-1-original claim | variant-1-original evidence | variant-2-original verdict | variant-2-original claim | variant-2-original evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| INV-1 | Addresses boundary conditions for collections (empty, single-element, maximum size) | MET | INV-1 is met in variant-1-original | F5: the empty/unreadable Orca list case of net-status; F11/F3 none; F5 cites commands.py:158-162. | NOT MET | INV-1 is not met in variant-2-original | No empty, single-element or maximum-size case; searched all sections. |
| INV-2 | Handles state variable interactions across component boundaries | MET | INV-2 is met in variant-1-original | F3 and F9: state of the working-tree draft across tasks masks the dependency gaps and the red window. | NOT MET | INV-2 is not met in variant-2-original | No state interaction across tasks or components; searched all sections. |
| INV-3 | Identifies guard condition gaps (missing validation, unguarded type assumptions) | MET | INV-3 is met in variant-1-original | F8: missing stub guard (worker.run_tick) before a tick test; F5 missing guard for unreadable list. | NOT MET | INV-3 is not met in variant-2-original | No guard-condition gap named; searched all sections. |
| INV-4 | Covers count divergence scenarios (off-by-one, inclusive/exclusive ranges) | MET | INV-4 is met in variant-1-original | '100 + 45 + 60 + 30 = 235 of 240' checked; F6 checks the leaf count of the cli: asks step. | NOT MET | INV-4 is not met in variant-2-original | The one count given ('Fully adherent: 4') is wrong; no off-by-one or range case. |
| INV-5 | Considers interaction effects when features or components combine | MET | INV-5 is met in variant-1-original | F4: removing two RULE_PHRASES entries interacts with the _RESTART_RULES tuple at collection. | MET | INV-5 is met in variant-2-original | 'Task 10 carries the new fields into the developer guide; Task 12 does not carry them into the release test': an interaction between two tasks' outputs. |
| Subtotal |  | 5/5 |  |  | 1/5 |  |  |

### Qualitative summary and combined scores

| Candidate | Total MET | Denominator | Qualitative | Quantitative | Combined |
| --- | --- | --- | --- | --- | --- |
| variant-1-original | 24 | 30 | 0.80000000000000004 | 0.82214285714285718 | 0.81107142857142867 |
| variant-2-original | 16 | 30 | 0.53333333333333333 | 0.89166666666666672 | 0.71250000000000002 |

### Edge Case Floor Check

| Candidate | Invariant subtotal | Eligible |
| --- | --- | --- |
| variant-1-original | 5/5 | true |
| variant-2-original | 1/5 | true |

Floor suspended: false
Floor warning: None

### Selected base

variant-1-original
<!-- END VALIDATED SCORING -->

**Scoring record validation**: `uv run --no-project --no-sync python -I ~/.claude/skills/sc-adversarial-protocol/scripts/validate_scoring.py <artifacts>/scoring-record.json --candidates <artifacts>/candidate-inputs.json --report <artifacts>/base-selection.md`; its stdout is saved as `validated-scoring.json` beside this file (see that file and `merge-log.md` for the exit status).

## Position-Bias Mitigation

Pass 1 evaluated the cards in input order (variant 1, then variant 2); pass 2 in reverse order. All 30 stable criterion ids were scored in both passes for both cards.

| Criterion | Variant | Pass 1 | Pass 2 | Agreement | Final |
|-----------|---------|--------|--------|-----------|-------|
| CORR-1 | variant-1-original | MET | NOT MET | DISAGREE | NOT MET (F4 overclaims what Task 8 misses; F2 overstates) |
| COMP-1 | variant-2-original | MET | NOT MET | DISAGREE | MET (all five work groups are named and given a status; their wrong status counts under CORR-1) |
| RISK-3 | variant-2-original | MET | NOT MET | DISAGREE | NOT MET (one failure mode, no recovery procedure) |

Disagreements re-evaluated: 3. Final verdicts changed from pass 1: 2 (variant 1 CORR-1, variant 2 RISK-3); from pass 2: 1 (variant 2 COMP-1).

## Combined Scoring: margin and tiebreaker

- Margin between the two combined scores: 0.811071 against 0.7125, a difference of 0.0986 (9.9 points), above the 5% threshold.
- Tiebreaker applied: No. (Had it been needed, level 1 would also pick variant 1: of the 9 S/C/X diff points it won 6 against 3 for variant 2, see `debate-transcript.md`.)
- Edge case floor: both cards meet it (variant 1: 5/5; variant 2: 1/5); not suspended.

## Selected Base: variant-1-original (reviewer card 1, analyzer)

### Selection Rationale
Variant 2 scores higher on the quantitative layer only because of layout (three H2 sections against one) and because its single finding makes fewer, broader claims; its broad claims ("4 of 5 work groups fully adherent", "the replacement tests are covered") were withdrawn by its own advocate. Variant 1 wins the qualitative layer 24/30 against 16/30: it holds both blocking defects the debate confirmed (R1-F1, and the G08 locus inside R1-F6), all seven Medium findings, and its citations held on re-reading. Both advocates named variant 1 the better base in Round 2 ("Variant 1 is the better base card", `round2-advocate-2.md`).

### Strengths to Preserve from Base
1. The eleven findings with file:line citations, all re-verified by both advocates.
2. The "What matches" paragraph (what was checked and found equal), which makes the card's coverage auditable.
3. The exact locus of the G08 fix (lines 49-51) and the false G11 / catalogue premises of Task 12.

### Strengths to Incorporate from Non-Base Variants
1. From variant 2, F1: the blocking grade of the G08 release-test gap, its tie to `source.md:39` and to plan line 155 (Task 10 carries the new keys, Task 12 does not), and its demand that Task 12 cover "the new meaning of its exit status".
2. From variant 2's Adherence summary: the per-work-group locus (every blocking defect sits in text group D of `source.md:49`), corrected as the debate found.
3. From the debate (both advocates): the corrected blocking flags (R1-F2 down to Medium, R1-F6's G08 half up to Blocking, R1-F9 up to Medium), the narrowed scope of R1-F4, and R1-F10 / R1-F11 rejected as plan defects.
