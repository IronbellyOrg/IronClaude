# Base Selection Report

Generated: 2026-12-18T00:16:57Z. Candidates (input order, from candidate-inputs.json saved before evaluation): reviewer-1-card (sonnet:analyzer, calibrated 0.82), reviewer-2-card (haiku:qa, calibrated 0.73), reviewer-3-card (opus:refactorer, calibrated 0.89). The variants are three review verdicts about one plan, so the 30-criterion rubric is applied to each card as a review artifact (a criterion is MET only with specific evidence from the card or from the debate record). Scoring record: scoring-record.json (built by build-scoring-record.py from the evaluation table, which holds every pass-1 and pass-2 verdict and its evidence). Validation of the record and of this report is recorded at the end of this file.

## Quantitative Scoring (50% weight)

The quantitative layer is computed from the card text. Two inputs are orchestrator-judged rather than scripted, as the coverage matrix of the reflect run also notes: which source requirements a card references (RC), and the claim and contradiction counts (IC). The other metrics come from counts (grep of file:line citations and vague words in variant-N-original.md; top-level keys).

| Metric | Weight | reviewer-1-card | reviewer-2-card | reviewer-3-card |
|--------|--------|-----------------|-----------------|-----------------|
| requirement_coverage (RC) | 0.30 | 0.80 (8 of 10 spec acceptance lines referenced: 24, 25, 26, 27, 28, 29, 30, 31) | 0.90 (9 of 10: 24, 25, 26, 27, 28, 29, 30, 31, 33) | 0.70 (7 of 10: 24, 26, 27, 28, 29, 30, 32) |
| internal_consistency (IC) | 0.25 | 0.947 (1 contradiction, X-003, in 19 claims = 4 findings + 15 verified_ok) | 1.000 (0 in 7 claims) | 1.000 (0 in 15 claims) |
| specificity_ratio (SR) | 0.15 | 0.967 (29 file:line citations; 1 vague phrase, "can be argued") | 1.000 (6 citations; 0 vague) | 1.000 (38 citations; 0 vague) |
| dependency_completeness (DC) | 0.15 | 1.000 (1 internal reference, "see A1", resolves) | 1.000 (no internal references, none unresolved) | 1.000 (2 internal references, R1 and R2, resolve) |
| section_coverage (SC) | 0.15 | 1.000 (7 top-level keys; max 7) | 1.000 (7) | 1.000 (7) |
| quant_score | | recorded in the validated block below | recorded in the validated block below | recorded in the validated block below |

Formula: quant = RC x 0.30 + IC x 0.25 + SR x 0.15 + DC x 0.15 + SC x 0.15. Edge: the spec has no REQ ids in a form a card can grep, so RC uses the ten acceptance lines at source.md:24-33 as the requirements. Limits: RC and IC are judgment counts, not a script; the quantitative layer favours short cards (V2 scores highest on it) which is why the qualitative layer, which needs evidence per criterion, carries equal weight.

## Qualitative Scoring (50% weight), edge-case floor, combined scores and selected base

The block below is the validator's output (scripts/validate_scoring.py --render-report) and is the single authority for every verdict, subtotal, /30 total, component and combined score, floor status and the selected id. It is not edited or repeated elsewhere in this file.

<!-- BEGIN VALIDATED SCORING -->
## Validated qualitative scoring

### Completeness (5 criteria)

| Criterion | Meaning | reviewer-1-card verdict | reviewer-1-card claim | reviewer-1-card evidence | reviewer-2-card verdict | reviewer-2-card claim | reviewer-2-card evidence | reviewer-3-card verdict | reviewer-3-card claim | reviewer-3-card evidence |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| COMP-1 | Covers all explicit requirements from source input | MET | COMP-1 (applied to the card as a review artifact) is met in reviewer-1-card | v1:6-34 producer pin A1; v1:73-80 Part A premise and seeding; v1:77 unread negatives; v1:81 detect interaction. Covers the spec acceptance areas 24-30. | MET | COMP-1 (applied to the card as a review artifact) is met in reviewer-2-card | v2:32 'Reviewed all ten acceptance bullets and all seven tasks'; v2:28-31 verified_ok spans observation, tick, cleaned-row and replay areas. | MET | COMP-1 (applied to the card as a review artifact) is met in reviewer-3-card | v3:41-51 allowed-file scope, task order, Part B scope, keep-incomplete cases and Task 7 count; v3:52 'checked' list names every plan task and the spec. |
| COMP-2 | Addresses edge cases and failure scenarios | MET | COMP-2 (applied to the card as a review artifact) is met in reviewer-1-card | v1:76-78 failure scenarios: the exit-note exemption cannot hide an unreadable transcript; an unscanned contract source forces could not determine. | MET | COMP-2 (applied to the card as a review artifact) is met in reviewer-2-card | v2:28 verified_ok lists invalid lifecycle values, mixed reasons, look-alike sources, cut worker output and source gaps as covered edge cases. | MET | COMP-2 (applied to the card as a review artifact) is met in reviewer-3-card | v3:19 'a strict verifier fails correct code, or the check has to be waived by judgment'; v3:44 without Part B a finished to could-not-determine flip becomes a class_changed candidate. |
| COMP-3 | Includes dependencies and prerequisites | MET | COMP-3 (applied to the card as a review artifact) is met in reviewer-1-card | v1:88 'Existing test helpers named in the plan exist ... All eight test files named in Task 6's acceptance exist'. | NOT MET | COMP-3 (applied to the card as a review artifact) is not met in reviewer-2-card | No evidence found: searched v2:1-33 for task order, dependencies or prerequisites. | MET | COMP-3 (applied to the card as a review artifact) is met in reviewer-3-card | v3:43 'Dependencies are not circular and the order works: 1 -&gt; 2 -&gt; 4, 3 -&gt; 4, 4 -&gt; 5 -&gt; 6 -&gt; 7'. |
| COMP-4 | Defines success/completion criteria | MET | COMP-4 (applied to the card as a review artifact) is met in reviewer-1-card | v1:6-71 each finding states grade, blocking_reason, consequence_if_corrected and suggested_fix. | MET | COMP-4 (applied to the card as a review artifact) is met in reviewer-2-card | v2:5-26 Q1 to Q3 each carry grade, consequence_if_corrected and suggested_fix. | MET | COMP-4 (applied to the card as a review artifact) is met in reviewer-3-card | v3:5-40 each finding has grade, blocking_reason, consequence_if_corrected and suggested_fix. |
| COMP-5 | Specifies what is explicitly out of scope | MET | COMP-5 (applied to the card as a review artifact) is met in reviewer-1-card | v1:4 'It is outside the Tasks 4 and 6 lens'; v1:93-95 'Not covered: exact line numbers in test_classify.py, and whether the positive replay prints as the plan expects'. | MET | COMP-5 (applied to the card as a review artifact) is met in reviewer-2-card | v2:32 'No commands or tests were run. Type-error verification remains unconfirmed'. | MET | COMP-5 (applied to the card as a review artifact) is met in reviewer-3-card | v3:54 'Not checked: whether the sweep test world can actually produce a settled Orca row through to_json without touching a file outside the allowed list'. |
| Subtotal |  | 5/5 |  |  | 4/5 |  |  | 5/5 |  |  |

### Correctness (5 criteria)

| Criterion | Meaning | reviewer-1-card verdict | reviewer-1-card claim | reviewer-1-card evidence | reviewer-2-card verdict | reviewer-2-card claim | reviewer-2-card evidence | reviewer-3-card verdict | reviewer-3-card claim | reviewer-3-card evidence |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| CORR-1 | No factual errors or hallucinated claims | MET | CORR-1 (applied to the card as a review artifact) is met in reviewer-1-card | round-2-advocate-1.md:43 and round-1-advocate-3.md:34 found no outright false claim; the A1 mechanism was confirmed by probe-lifecycle.py output (settled, settled, settled, unknown, running). | MET | CORR-1 (applied to the card as a review artifact) is met in reviewer-2-card | round-1-advocate-2.md:21 and diff-analysis C-004: Q2's pointer correction is true (test_observation.py:286-327 builds rows through as_row); Q1 citations hold. | MET | CORR-1 reconciled after comparing both passes for reviewer-3-card | Comparison of both passes: the overstated words concern grade and wording of true statements ('as described' for the helper; the replay prints no count). No false citation or fabricated fact was found by any advocate, so MET. |
| CORR-2 | Technical approaches are feasible with stated constraints | MET | CORR-2 (applied to the card as a review artifact) is met in reviewer-1-card | v1:29-34 A1 suggested_fix to_json(run(sweep_input(..., orca_rows=[orca(outcome='succeeded')]), ctx), ctx, '') was run in probe-lifecycle.py and printed settled for succeeded, partial and failed. | NOT MET | CORR-2 (applied to the card as a review artifact) is not met in reviewer-2-card | No evidence found: v2:12 Q1 suggested_fix names no mechanism, so feasibility inside the allowed files is not shown by the card (searched v2:5-26). | MET | CORR-2 (applied to the card as a review artifact) is met in reviewer-3-card | v3:19 and v3:26 give concrete rewordings and a rules mapping; v3:12 flags the R1 world-fixture route as [INFERRED]. |
| CORR-3 | Terminology used consistently and accurately throughout | MET | CORR-3 (applied to the card as a review artifact) is met in reviewer-1-card | v1:7-71 lifecycle, to_json, dimensions, Row and unread are used with one meaning throughout. | MET | CORR-3 (applied to the card as a review artifact) is met in reviewer-2-card | v2:10, v2:17, v2:24 use 'tasklist' for the plan consistently. | MET | CORR-3 (applied to the card as a review artifact) is met in reviewer-3-card | v3:5-51 terms used with one meaning. |
| CORR-4 | No internal contradictions (cross-validated with quantitative IC metric) | NOT MET | CORR-4 (applied to the card as a review artifact) is not met in reviewer-1-card | v1:4 and v1:32-34 grade A1 Blocking yet say it 'can be argued down' and to 'downgrade this to Medium' (diff point X-003, conceded in round-1-advocate-1.md:30). | MET | CORR-4 (applied to the card as a review artifact) is met in reviewer-2-card | v2:5-31 no statement of Q1 to Q3 or verified_ok contradicts another. | MET | CORR-4 (applied to the card as a review artifact) is met in reviewer-3-card | v3:5-54 no finding contradicts another; the closing note v3:54 agrees with R2's grade rationale. |
| CORR-5 | Claims supported by evidence or rationale within the document | MET | CORR-5 (applied to the card as a review artifact) is met in reviewer-1-card | v1:15-22, v1:42, v1:55 and v1:67 each finding has an evidence field with file and line. | MET | CORR-5 (applied to the card as a review artifact) is met in reviewer-2-card | v2:10, v2:17, v2:24 each finding cites file and line evidence. | MET | CORR-5 (applied to the card as a review artifact) is met in reviewer-3-card | v3:10, v3:17, v3:24, v3:31, v3:38 every finding cites file and line evidence. |
| Subtotal |  | 4/5 |  |  | 4/5 |  |  | 5/5 |  |  |

### Structure (5 criteria)

| Criterion | Meaning | reviewer-1-card verdict | reviewer-1-card claim | reviewer-1-card evidence | reviewer-2-card verdict | reviewer-2-card claim | reviewer-2-card evidence | reviewer-3-card verdict | reviewer-3-card claim | reviewer-3-card evidence |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| STR-1 | Logical section ordering (prerequisites before dependents) | MET | STR-1 (applied to the card as a review artifact) is met in reviewer-1-card | v1:1-96 verdict, findings, verified_ok, checked, self_confidence in the card order. | MET | STR-1 (applied to the card as a review artifact) is met in reviewer-2-card | v2:1-33 verdict, findings, verified_ok, checked, self_confidence. | MET | STR-1 (applied to the card as a review artifact) is met in reviewer-3-card | v3:1-54 card order. |
| STR-2 | Consistent hierarchy depth (no orphaned subsections) | MET | STR-2 (applied to the card as a review artifact) is met in reviewer-1-card | v1:6-71 four findings at the same depth with the same keys. | MET | STR-2 (applied to the card as a review artifact) is met in reviewer-2-card | v2:5-26 three findings at one depth. | MET | STR-2 (applied to the card as a review artifact) is met in reviewer-3-card | v3:5-40 five findings at one depth. |
| STR-3 | Clear separation of concerns between sections | MET | STR-3 (applied to the card as a review artifact) is met in reviewer-1-card | v1:5 findings, v1:72 verified_ok and v1:89 checked are separate keys. | MET | STR-3 (applied to the card as a review artifact) is met in reviewer-2-card | v2:5, v2:27, v2:32 separate keys. | MET | STR-3 (applied to the card as a review artifact) is met in reviewer-3-card | v3:5, v3:41, v3:52 separate keys. |
| STR-4 | Navigation aids present (table of contents, cross-references, or index) | MET | STR-4 (applied to the card as a review artifact) is met in reviewer-1-card | v1:4 '(see A1)' cross-reference; findings carry ids A1 to A4. | NOT MET | STR-4 (applied to the card as a review artifact) is not met in reviewer-2-card | No evidence found: searched v2:1-33 for cross-references between findings or an index. | MET | STR-4 (applied to the card as a review artifact) is met in reviewer-3-card | v3:54 closing note refers to R1 and R2; v3:12 cites plan lines and the spec. |
| STR-5 | Follows conventions of the artifact type | MET | STR-5 (applied to the card as a review artifact) is met in reviewer-1-card | v1:1-96 follows the reviewer-card schema (reviewer, persona, verdict, findings, verified_ok, checked, self_confidence). | MET | STR-5 (applied to the card as a review artifact) is met in reviewer-2-card | v2:1-33 follows the reviewer-card schema. | MET | STR-5 (applied to the card as a review artifact) is met in reviewer-3-card | v3:1-54 follows the reviewer-card schema. |
| Subtotal |  | 5/5 |  |  | 4/5 |  |  | 5/5 |  |  |

### Clarity (5 criteria)

| Criterion | Meaning | reviewer-1-card verdict | reviewer-1-card claim | reviewer-1-card evidence | reviewer-2-card verdict | reviewer-2-card claim | reviewer-2-card evidence | reviewer-3-card verdict | reviewer-3-card claim | reviewer-3-card evidence |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| CLR-1 | Unambiguous language (no "should consider", "might", "as appropriate") | NOT MET | CLR-1 reconciled after comparing both passes for reviewer-1-card | Comparison of both passes: v1:4 and v1:32-34 state two grades for A1; the V1 advocate conceded 'A finding should state one grade' (round-2-advocate-1.md:8). A stated hedge on a grade is still ambiguous, so NOT MET. | MET | CLR-1 (applied to the card as a review artifact) is met in reviewer-2-card | v2:5-33 no hedging phrases (grep for vague terms: 0). | MET | CLR-1 (applied to the card as a review artifact) is met in reviewer-3-card | v3:12 and v3:54 tag uncertainty as [INFERRED] once, explicitly; grep for vague terms: 0. |
| CLR-2 | Concrete rather than abstract (specific actions, not general principles) | MET | CLR-2 (applied to the card as a review artifact) is met in reviewer-1-card | v1:29-34 A1 fix names the exact call and assertion. | NOT MET | CLR-2 (applied to the card as a review artifact) is not met in reviewer-2-card | No evidence found: v2:12 'a mandatory test that builds a settled Orca row' names no helper, call or file. | MET | CLR-2 (applied to the card as a review artifact) is met in reviewer-3-card | v3:19 quotes the replacement wording; v3:26 names the rules mapping. |
| CLR-3 | Each section has a clear purpose statement or can be summarized in one sentence | MET | CLR-3 (applied to the card as a review artifact) is met in reviewer-1-card | v1:9-14, v1:38-45, v1:50-56, v1:61-67 each finding opens with one claim. | MET | CLR-3 (applied to the card as a review artifact) is met in reviewer-2-card | v2:9, v2:16, v2:23 one-sentence claims. | MET | CLR-3 (applied to the card as a review artifact) is met in reviewer-3-card | v3:9, v3:16, v3:23, v3:30, v3:37 one-sentence claims. |
| CLR-4 | Acronyms and domain terms defined on first use | NOT MET | CLR-4 (applied to the card as a review artifact) is not met in reviewer-1-card | No evidence found: searched v1:1-96; to_json, lifecycle, gone_only, UNREAD_NOTES and Part B are used without definition. | MET | CLR-4 (applied to the card as a review artifact) is met in reviewer-2-card | v2:9-16 plain-language phrases ('settled Orca row', 'real JSON producer', 'classifier test') with no undefined identifiers. | NOT MET | CLR-4 (applied to the card as a review artifact) is not met in reviewer-3-card | No evidence found: searched v3:1-54; Part B, world fixture, gone_only and to_json are used without definition. |
| CLR-5 | Actionable next steps or decision points clearly identified | MET | CLR-5 (applied to the card as a review artifact) is met in reviewer-1-card | v1:29, v1:46, v1:57, v1:69 each finding ends with a suggested_fix. | MET | CLR-5 (applied to the card as a review artifact) is met in reviewer-2-card | v2:12, v2:19, v2:26 each finding ends with a suggested_fix. | MET | CLR-5 (applied to the card as a review artifact) is met in reviewer-3-card | v3:12, v3:19, v3:26, v3:33, v3:40 each finding ends with a suggested_fix. |
| Subtotal |  | 3/5 |  |  | 4/5 |  |  | 4/5 |  |  |

### Risk Coverage (5 criteria)

| Criterion | Meaning | reviewer-1-card verdict | reviewer-1-card claim | reviewer-1-card evidence | reviewer-2-card verdict | reviewer-2-card claim | reviewer-2-card evidence | reviewer-3-card verdict | reviewer-3-card claim | reviewer-3-card evidence |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RISK-1 | Identifies at least 3 risks with probability and impact assessment | MET | RISK-1 (applied to the card as a review artifact) is met in reviewer-1-card | v1:5-71 four findings each with a grade (impact); v1:96 self_confidence 'about 0.9 on no Blocking defect in Tasks 4 and 6; about 0.55 on the grade of A1'. | NOT MET | RISK-1 (applied to the card as a review artifact) is not met in reviewer-2-card | No evidence found: searched v2:5-26 and v2:33; three findings (one Blocking, two Notes) with no per-risk probability or confidence. | NOT MET | RISK-1 (applied to the card as a review artifact) is not met in reviewer-3-card | No evidence found: five findings with grades and v3:53 self_confidence 0.75, but no per-risk probability. |
| RISK-2 | Provides mitigation strategy for each identified risk | MET | RISK-2 (applied to the card as a review artifact) is met in reviewer-1-card | v1:29-34, v1:46, v1:57, v1:69-71 a suggested_fix per finding. | MET | RISK-2 (applied to the card as a review artifact) is met in reviewer-2-card | v2:12, v2:19, v2:26 a suggested_fix per finding. | MET | RISK-2 (applied to the card as a review artifact) is met in reviewer-3-card | v3:12, v3:19, v3:26, v3:33, v3:40 a suggested_fix per finding. |
| RISK-3 | Addresses failure modes and recovery procedures | MET | RISK-3 (applied to the card as a review artifact) is met in reviewer-1-card | v1:78 an unscanned contract source forces could not determine, which is why a finished row flips class after cleanup; v1:81 unread freezes a candidate while an empty diff pops it. | NOT MET | RISK-3 (applied to the card as a review artifact) is not met in reviewer-2-card | No evidence found: v2:11 gives only Q1's consequence; no failure mode or recovery discussed (searched v2:5-33). | MET | RISK-3 (applied to the card as a review artifact) is met in reviewer-3-card | v3:19 a strict verifier fails correct code or the check is waived; v3:44 detect would turn finished to could-not-determine into a class_changed candidate. |
| RISK-4 | Considers external dependencies and their failure scenarios | MET | RISK-4 (applied to the card as a review artifact) is met in reviewer-1-card | v1:76 fenced_evidence is never assigned (dependence on the producer); v1:79 WORKTREE_GONE_REASON at probes.py:2133 and the kept-copy answer. | NOT MET | RISK-4 (applied to the card as a review artifact) is not met in reviewer-2-card | No evidence found: external tooling or file dependencies are not discussed beyond the one-line v2:32. | MET | RISK-4 (applied to the card as a review artifact) is met in reviewer-3-card | v3:12 and v3:54 allowed-file dependence; v3:47 probes.WORKTREE_GONE_REASON pinned through test_probes_allowlist.py, which is not edited. |
| RISK-5 | Includes monitoring or validation mechanism for risk detection | MET | RISK-5 (applied to the card as a review artifact) is met in reviewer-1-card | v1:29-34 an executable to_json assertion; v1:89-95 'checked' lists what was read and what was not. | MET | RISK-5 (applied to the card as a review artifact) is met in reviewer-2-card | v2:12 Q1 fix is a mandatory test asserting lifecycle equal to settled. | MET | RISK-5 (applied to the card as a review artifact) is met in reviewer-3-card | v3:12 R1 fix asserts dimensions.lifecycle equal to settled; v3:19 R2 gives a runnable rewording of the check. |
| Subtotal |  | 5/5 |  |  | 2/5 |  |  | 4/5 |  |  |

### Invariant & Edge Case Coverage (5 criteria)

| Criterion | Meaning | reviewer-1-card verdict | reviewer-1-card claim | reviewer-1-card evidence | reviewer-2-card verdict | reviewer-2-card claim | reviewer-2-card evidence | reviewer-3-card verdict | reviewer-3-card claim | reviewer-3-card evidence |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| INV-1 | Addresses boundary conditions for collections (empty, single-element, maximum size) | MET | INV-1 (applied to the card as a review artifact) is met in reviewer-1-card | v1:80 'Reduced live payload: 23 rows ... (3 of them with duplicated sources, so set equality is needed)' addresses duplicated collection members. | NOT MET | INV-1 (applied to the card as a review artifact) is not met in reviewer-2-card | No evidence found: searched v2:27-32 for empty, single-element or maximum collection cases. | NOT MET | INV-1 reconciled after comparing both passes for reviewer-3-card | Comparison of both passes: the empty worker-list at v3:10 is incidental fixture evidence for R1's fix, not an analysis of a collection boundary in the plan, so NOT MET. |
| INV-2 | Handles state variable interactions across component boundaries | MET | INV-2 (applied to the card as a review artifact) is met in reviewer-1-card | v1:81 a cleaned row pops unread_ticks; new_decision runs before diff_fields; an empty diff pops the candidate. | MET | INV-2 reconciled after comparing both passes for reviewer-2-card | Comparison of both passes: v2:30 cites a specific interaction (finished versus working baseline with a new decision) tied to cleaned-row tests; the evidence is specific, so MET. | MET | INV-2 (applied to the card as a review artifact) is met in reviewer-3-card | v3:44 the Part B guard in diff_fields makes detect pop the candidate; the new_decision path runs before diff_fields. |
| INV-3 | Identifies guard condition gaps (missing validation, unguarded type assumptions) | MET | INV-3 (applied to the card as a review artifact) is met in reviewer-1-card | v1:73-74 lifecycle is added outside the ok clause so an absent or non-string value never makes the payload unusable; the Unusable checks are untouched. | NOT MET | INV-3 (applied to the card as a review artifact) is not met in reviewer-2-card | No evidence found: searched v2:1-33 for guard-condition gaps or unguarded type assumptions. | MET | INV-3 (applied to the card as a review artifact) is met in reviewer-3-card | v3:48 existing unread tests keep passing because lifecycle defaults to absent; v3:46 a defaulted cleaned field keeps keyword-built Row helpers valid. |
| INV-4 | Covers count divergence scenarios (off-by-one, inclusive/exclusive ranges) | MET | INV-4 (applied to the card as a review artifact) is met in reviewer-1-card | v1:84 HYSTERESIS_S is 240 so scans 300 s apart confirm; v1:87 Task 7 member count 2+5+4+1+1 = 13. | NOT MET | INV-4 (applied to the card as a review artifact) is not met in reviewer-2-card | No evidence found: searched v2:1-33 for count, off-by-one or range checks. | MET | INV-4 (applied to the card as a review artifact) is met in reviewer-3-card | v3:51 'Task 7's thirteen members add up: 2 + 5 + 4 + 1 + 1 = 13'; v3:43 equality pin ordering. |
| INV-5 | Considers interaction effects when features or components combine | MET | INV-5 (applied to the card as a review artifact) is met in reviewer-1-card | v1:81 Part A and changes.detect interaction; v1:83 the terminal_ask ordering at changes.py:266-271 versus :288. | NOT MET | INV-5 (applied to the card as a review artifact) is not met in reviewer-2-card | No evidence found: searched v2:1-33 for interaction effects between combined changes. | MET | INV-5 (applied to the card as a review artifact) is met in reviewer-3-card | v3:44 Part B versus changes.detect ordering; v3:43 the equality pin fails until Task 4 adds the constant. |
| Subtotal |  | 5/5 |  |  | 1/5 |  |  | 4/5 |  |  |

### Qualitative summary and combined scores

| Candidate | Total MET | Denominator | Qualitative | Quantitative | Combined |
| --- | --- | --- | --- | --- | --- |
| reviewer-1-card | 27 | 30 | 0.90000000000000002 | 0.92184210526315791 | 0.91092105263157896 |
| reviewer-2-card | 19 | 30 | 0.6333333333333333 | 0.97000000000000008 | 0.80166666666666675 |
| reviewer-3-card | 27 | 30 | 0.90000000000000002 | 0.91000000000000003 | 0.90500000000000003 |

### Edge Case Floor Check

| Candidate | Invariant subtotal | Eligible |
| --- | --- | --- |
| reviewer-1-card | 5/5 | true |
| reviewer-2-card | 1/5 | true |
| reviewer-3-card | 4/5 | true |

Floor suspended: false
Floor warning: None

### Selected base

reviewer-3-card
<!-- END VALIDATED SCORING -->

## Position-Bias Mitigation

Pass 1 evaluated the cards in input order (reviewer-1-card, reviewer-2-card, reviewer-3-card); pass 2 in reverse order (reviewer-3-card, reviewer-2-card, reviewer-1-card). Both passes hold all 30 criterion IDs for every card. Four criteria disagreed; each was re-evaluated with both passes' evidence side by side (the reconciliation rows in scoring-record.json carry pass_1_evidence and pass_2_evidence copied exactly).

| Criterion | Variant | Pass 1 | Pass 2 | Agreement | Final |
|-----------|---------|--------|--------|-----------|-------|
| CLR-1 | reviewer-1-card | NOT MET (two grades for A1) | MET (the hedge is an explicit condition) | DISAGREE | NOT MET (a finding should state one grade; conceded by the V1 advocate, round-2-advocate-1.md:8) |
| INV-2 | reviewer-2-card | MET (v2:30 finished versus working baseline) | NOT MET (a list of plan tests only) | DISAGREE | MET (the evidence is specific) |
| CORR-1 | reviewer-3-card | MET | NOT MET (R3 and R5 overstated) | DISAGREE | MET (overstated wording of true statements; no false citation found) |
| INV-1 | reviewer-3-card | NOT MET | MET (empty worker-list at v3:10) | DISAGREE | NOT MET (incidental fixture evidence, not a boundary analysis) |

Disagreements re-evaluated: 4. Final verdicts that differ from pass 1: 0. Final verdicts that differ from pass 2: 4 of 4 (pass 2 flipped in each case). No criterion was averaged; only final verdicts are summed (by the validator).

## Margin and tiebreaker

- Eligibility: all three cards meet the edge-case floor (each invariant subtotal is at least 1 of 5; see the validated floor table), so all enter ranking.
- Margin: the top two combined scores (reviewer-1-card and reviewer-3-card) differ by about 0.006, which is below the 0.05 threshold, so the tiebreaker protocol (scoring-protocol.md A.4) applies. reviewer-2-card is about 0.10 behind and out of contention.
- Level 1, debate performance (points won in Step 2, from the scoring matrix in debate-transcript.md; merge outcomes are not counted for any card): reviewer-3-card won 7 of 20 points (S-001, S-004, C-002, C-003, C-006, X-001, X-002 = 35%); reviewer-1-card won 3 (S-002, S-003, C-008 = 15%); reviewer-2-card won 2 (C-005, C-007 = 10%). The gap between the top two is 20 percentage points, well beyond 5%, so level 1 decides.
- Tiebreaker applied: Yes (level 1). Selected base: reviewer-3-card (opus:refactorer), consistent with `selected_base` in the validated block.

## Selection Rationale

reviewer-3-card ties reviewer-1-card on the qualitative total and trails it by a hair on the quantitative layer, because it references fewer spec acceptance lines (it left out the type-check and git-status lines) while reviewer-1-card carries one self-contradiction. Level 1 of the tiebreaker goes to reviewer-3-card because the debate settled more points in its favour, mainly the grade questions on the Task 4 acceptance line (C-002, X-001) and the scan() helper (C-003, X-002), plus the narrowing of the replay-wording points (C-006). The merged verdict is a union of all three cards, so the choice of base fixes the skeleton (finding structure and grading style), not the content.

### Strengths to Preserve from Base (reviewer-3-card)
1. R2: the internal contradiction between the Task 4 acceptance line and the plan's own prescribed code (plan lines 20, 79, 85, 106), with a concrete rewording.
2. R3: the missing per-row rule argument in the Task 2 scan() helper, with a concrete fix.
3. Its verified_ok set that no other card made: dependency order 1 -> 2 -> 4, 3 -> 4, 4 -> 5 -> 6 -> 7; no test pins the wording that changes; a defaulted `cleaned` keeps keyword-built Row helpers valid; the keep-incomplete cases already pass; allowed-file scope.
4. Its honesty about the unchecked fixture route, which the debate then closed with a run.

### Strengths to Incorporate from Non-Base Variants
1. From reviewer-1-card: the A1 repair route through the classify helpers and `report.to_json` (U-008), proven by a run in this debate; the premise chain behind Part A (U-001); the interaction with changes.detect (U-002); the live-payload arithmetic (U-003); the A2 observation that an existing in-file precedent edits a row after scan().
2. From reviewer-2-card: Q1's plain statement of the Missing finding, Q3 (no requirement ids in the plan, a Note), and the type-verification gap (C-007, now Medium).
3. From the debate: INV-003 (cleaned can swallow a real change on a row whose contract was read) and INV-004 (no planned case for a repeated gone source), plus the local-ruff-versus-pinned-ruff Note.

## Scoring record validation

Recorded at the end of Step 3 in the same folder: render exit 0 (rendered-scoring-block.md, render-stderr.txt), then `--report` on this file; only that final exit 0 produced validated-scoring.json. See the section below for the exit status.

### Validation status

- Render step: validate_scoring.py --render-report exited 0 (rendered-scoring-block.md; stderr in render-stderr.txt says only that rendering is not final acceptance).
- Final step: validate_scoring.py --report on this file with the unchanged original candidate manifest (candidate-inputs.json, saved before evaluation) exited 0; stdout saved as validated-scoring.json; report-stderr.txt is empty.
- Scope of the validator: it checks record completeness, arithmetic and the exact scoring block. It does not judge the evidence, the quantitative inputs (RC and IC are orchestrator-judged counts), or the tiebreaker decision, which are documented above.
