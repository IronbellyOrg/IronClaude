# Base Selection Report

## Quantitative Scoring (50% weight)

Computed deterministically by `scoring/quant_metrics.py` (output `scoring/quantitative-metrics.json`); running it twice gives the same numbers. Candidate ids: `reviewer-1-card` (Variant 1) and `reviewer-2-card` (Variant 2), saved in `candidate-inputs.json` before evaluation.

| Metric | Weight | Variant 1 (reviewer-1-card) | Variant 2 (reviewer-2-card) |
|--------|--------|-----------------------------|-----------------------------|
| requirement_coverage | 0.30 | 0.60 (9 of 15 matched: INF-001, 002, 003, 004, 005, 007, 009, 011, 012) | 0.40 (6 of 15 matched: INF-001, 004, 005, 006, 007, 010) |
| internal_consistency | 0.25 | 1.00 (0 intra-card contradictions in 20 scorable claims) | 0.944 (1 intra-card contradiction in 18 claims: header `claude-haiku-5-5` against self-report "OpenAI ChatGPT") |
| specificity_ratio | 0.15 | 1.00 (18 concrete units, 0 vague) | 1.00 (11 concrete units, 0 vague) |
| dependency_completeness | 0.15 | 1.00 (18 of 18 internal finding references resolve) | 1.00 (9 of 9 resolve) |
| section_coverage | 0.15 | 1.00 (1 of 1 H2 section) | 1.00 (1 of 1 H2 section) |
| quant_score | | in the validated block below | in the validated block below |

Method notes. Requirements: `source.md` has no formal requirement ids, so the 15 quote-pinned inferred rows INF-001 to INF-015 of the Tier 1 coverage matrix (`t1-card.md`) stand in for them; a row matches when its id appears in the card or any three consecutive words of its quote do. Claims: findings plus body bullet rows plus the header model line and the self-report line. Contradictions: taken from Step 1 (`diff-analysis.md`, S-004 note). Specificity units: findings claims and body bullet rows; concrete means a number, a backticked name, an issue number or a file name. References: finding ids named in the body (outside the sentence about the Tier 1 card) and in the calibration map, plus "row N" references.

## Qualitative Scoring (50% weight): Additive Binary Rubric

Two independent evaluator agents scored all 30 stable criterion ids of `refs/scoring-protocol.md` A.2 for both candidates: pass 1 in input order (Variant 1, then Variant 2; `scoring/pass-1.json`), pass 2 in reverse order (Variant 2, then Variant 1; `scoring/pass-2.json`). The orchestrator reconciled every disagreement (see Position-Bias Mitigation). The block below is the unedited stdout of `validate_scoring.py --render-report` and is the only place the scoring cells appear.
<!-- BEGIN VALIDATED SCORING -->
## Validated qualitative scoring

### Completeness (5 criteria)

| Criterion | Meaning | reviewer-1-card verdict | reviewer-1-card claim | reviewer-1-card evidence | reviewer-2-card verdict | reviewer-2-card claim | reviewer-2-card evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| COMP-1 | Covers all explicit requirements from source input | MET | COMP-1 is met in Variant 1 | Opening line 'Verdict: FAIL. I found 7 blocking defects and 4 non-blocking ones', a findings-v2 block F1-F11 with severity, blocking flag, category, citations, and a calibration yaml with per_finding confidence for every finding. | MET | COMP-1 is met in Variant 2 | Opening 'FAIL. The plan has seven blocking defects', deviation rows 1-8, a findings-v2 block F1-F8 with severity, blocking flag and citations, and a calibration yaml with per_finding confidence. |
| COMP-2 | Addresses edge cases and failure scenarios | MET | COMP-2 is met in Variant 1 | F1 and F2 (gates that cannot pass), F3 (grep that cannot print 0), F7 (rollback snapshot incomplete), F9 (lane id E2-L13 may shift) cover failure scenarios of the plan. | MET | COMP-2 is met in Variant 2 | F1 (closed stories rejected by the live-state check), F4 (regression checker asserts exactly three owner files), F6 (zero-match search also hits author fields) cover failure scenarios of the plan. |
| COMP-3 | Includes dependencies and prerequisites | MET | COMP-3 is met in Variant 1 | F8: 'Task 5 depends only on Task 2 but its acceptance checks names against SPLIT-ALL after Task 6'; F10 names the missing baseline (Task 1 snapshot) the reviewer is not given. | MET | COMP-3 is met in Variant 2 | F5: 'The owner-table task consumes an iteration-4-files snapshot layout, but the existing snapshot lacks that file and the snapshot task preserves plan/work-map/iteration-4 instead' (a prerequisite between tasks). |
| COMP-4 | Defines success/completion criteria | MET | COMP-4 is met in Variant 1 | 'Each blocking defect is a check the plan itself requires, or a number it quotes, that cannot hold as written' states the rule behind the binary FAIL verdict, and each finding carries a blocking true/false flag. | NOT MET | COMP-4 is not met in Variant 2 | No evidence found - searched summary, deviation list, F1-F8 and notes. It labels findings 'Blocking (Missing)' and 'Blocking (Decision)' but never states what would make the plan pass or defines those labels. |
| COMP-5 | Specifies what is explicitly out of scope | NOT MET | COMP-5 is not met in Variant 1 | No evidence found - searched summary, findings F1-F11, self-report and calibration. Only 'I ran no commands and wrote no files' is given, which is a method note, not a statement of what is out of scope. | MET | COMP-5 is met in Variant 2 | 'These are pre-execution findings, not observed implementation regressions.' and F8 'this is an incomplete coverage audit, not missing implementation work', plus 'current remote state and byte-for-byte equality of the two handoff copies are unverified'. |
| Subtotal |  | 4/5 |  |  | 4/5 |  |  |

### Correctness (5 criteria)

| Criterion | Meaning | reviewer-1-card verdict | reviewer-1-card claim | reviewer-1-card evidence | reviewer-2-card verdict | reviewer-2-card claim | reviewer-2-card evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| CORR-1 | No factual errors or hallucinated claims | MET | CORR-1 is met in Variant 1 | Checked against the real files: 28 CLOSED rows (matches), author fields at open-issues-raw.json lines 10955 and 10989 (matches), 5 issues with a swill-ib assignee (matches: 973, 961, 956, 927, 672), reassign-rows.tsv has 23 rows with #376 and #1261 present and #313, #825, #1163 absent (matches; #376 is a Clay story and #1261 is not a plan story), snapshot lacks stories.json and PROCESS.md and apply-log.md (matches), check-handoff-regressions.py line 38 asserts len(epics) == 3 (matches), check-workmap.py lines 79-80 and line 322 'ALL CHECKS PASS' (matches), 16 William lines (matches). No wrong checked fact found. | MET | CORR-1 is met in Variant 2 | Checked against the real files: reassign-rows.tsv has 23 rows with 376 and 1261 outside the 24 and 313 and the closed stories absent (matches); 825.json and 1163.json keep swill-ib as assignee (matches); snapshot lacks iteration-4-files (matches); check-handoff-regressions.py lines 37-38 and check-workmap.py lines 74-83 (match); author field at open-issues-raw.json 10989 lies inside the cited range 10984-10990 (matches); 17 versus 18 keys and 13 remaining (matches). No wrong checked fact found. |
| CORR-2 | Technical approaches are feasible with stated constraints | MET | CORR-2 is met in Variant 1 | The card's approach is a static read with line-cited quotes, which fits a pre-execution review, and F9 proposes a feasible remedy: 'Locate the lane containing #991 instead.' | MET | CORR-2 is met in Variant 2 | The card respects the pre-execution constraint ('ran no commands', 'pre-execution findings') and F5 correctly notes the plan's fallback 'does not identify the file actually created'. |
| CORR-3 | Terminology used consistently and accurately throughout | NOT MET | CORR-3 is not met in reviewer-1-card (reconciled) | Re-evaluated with both passes: the sentence 'The Tier 1 card's F1, F2 and F3 are all true. I found four more blocking defects (F2, F3, F6 and F7 below)' uses the ids F2 and F3 for two different sets of findings in one paragraph, so terminology is not consistent throughout. Pass 2's general consistency does not cancel this specific reuse. | MET | CORR-3 is met in Variant 2 | Each summary row ('1 Blocking (Missing)' to '7 Blocking (Decision)', '8 Medium') matches its finding F1-F8 claim prefix and blocking flag; owner file, closed story and checker are used the same way throughout. |
| CORR-4 | No internal contradictions (cross-validated with quantitative IC metric) | MET | CORR-4 is met in Variant 1 | Header counts '7 blocking defects and 4 non-blocking ones' match the block (F1-F7 blocking true, F8-F11 blocking false); the F11 note that the script prints 'ALL CHECKS PASS' is consistent with line 322 and does not contradict F1. The F2/F3 id wording is an ambiguity, not a contradiction of claims. | NOT MET | CORR-4 is not met in Variant 2 | Header says 'model: claude-haiku-5-5' while the self-report says 'reviewer_model_self_report: OpenAI ChatGPT; exact model identifier unavailable', two incompatible statements about which model produced the card. |
| CORR-5 | Claims supported by evidence or rationale within the document | MET | CORR-5 is met in Variant 1 | Every finding has a citations array with path, line range and often a quote, for example F2 quotes 'assert len(epics) == 3, expected one epic per active owner' at check-handoff-regressions.py lines 37-38. | MET | CORR-5 is met in Variant 2 | Every finding has citations with path and line range, e.g. F4 cites scripts/check-handoff-regressions.py lines 37-38 and plan lines 140 and 149-153. |
| Subtotal |  | 4/5 |  |  | 4/5 |  |  |

### Structure (5 criteria)

| Criterion | Meaning | reviewer-1-card verdict | reviewer-1-card claim | reviewer-1-card evidence | reviewer-2-card verdict | reviewer-2-card claim | reviewer-2-card evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| STR-1 | Logical section ordering (prerequisites before dependents) | MET | STR-1 is met in Variant 1 | Order is verdict and summary bullets, then '## Findings block', then self-report, then calibration yaml; the summary precedes the detail it summarizes. | MET | STR-1 is met in Variant 2 | Verdict, deviation summary, notes, then '## Findings block', then self-report and calibration yaml. |
| STR-2 | Consistent hierarchy depth (no orphaned subsections) | MET | STR-2 is met in Variant 1 | One '## Findings block' heading with no deeper or orphaned subsections; findings are a flat F1-F11 list. | MET | STR-2 is met in Variant 2 | One '## Findings block' heading, flat deviation list 1-8 and flat F1-F8 list, no orphaned subsections. |
| STR-3 | Clear separation of concerns between sections | MET | STR-3 is met in Variant 1 | Summary bullets, findings-v2 block, 'reviewer_model_self_report' line and 'calibration:' yaml are separate parts with separate jobs. | MET | STR-3 is met in Variant 2 | Deviations summary, Notes line, findings-v2 block, self-report and calibration yaml are separate parts. |
| STR-4 | Navigation aids present (table of contents, cross-references, or index) | MET | STR-4 is met in Variant 1 | Stable finding ids F1-F11 with the summary bullets pointing to them ('(F1)', '(F6)'), and refs fields such as 'INF-007' linking findings to the coverage matrix rows. | MET | STR-4 is met in Variant 2 | Deviation rows 1-8 map in order to F1-F8, and refs fields such as 'INF-001','INF-004','INF-007' point at coverage matrix rows. |
| STR-5 | Follows conventions of the artifact type | MET | STR-5 is met in Variant 1 | Has the persona/model_class header, a Verdict, a fenced findings-v2 block with id, severity, blocking, category, lens, claim, refs, citations, and a calibration yaml: the review-card shape. | MET | STR-5 is met in Variant 2 | Persona/model_class header, verdict, fenced findings-v2 block with the required fields, and calibration yaml follow the review-card shape. |
| Subtotal |  | 5/5 |  |  | 5/5 |  |  |

### Clarity (5 criteria)

| Criterion | Meaning | reviewer-1-card verdict | reviewer-1-card claim | reviewer-1-card evidence | reviewer-2-card verdict | reviewer-2-card claim | reviewer-2-card evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| CLR-1 | Unambiguous language (no "should consider", "might", "as appropriate") | NOT MET | CLR-1 is not met in reviewer-1-card (reconciled) | Re-evaluated with both passes: V1-F9's claim 'so the id may shift' is a hedge of the same class as the listed 'might'. Pass 1 excused it as a calibrated risk statement, but the criterion lists the hedge class itself, and the same strict reading was applied to Variant 2 (no such hedge found). | MET | CLR-1 is met in Variant 2 | Claims are flat ('rejects closed stories', 'asserts exactly three owner files', 'A direct implementation fails the prescribed search'); no 'should consider', 'might' or 'as appropriate' found. |
| CLR-2 | Concrete rather than abstract (specific actions, not general principles) | MET | CLR-2 is met in Variant 1 | Specific lines, numbers and quotes: 'Two swill-ib hits ... (lines 10955 and 10989)', '28 CLOSED rows, including #825 (line 109) and #1163 (line 118)', '23 rows, not 22'. | MET | CLR-2 is met in Variant 2 | 'the reassignment file has 23 rows, not 22, includes 376 and 1261', 'uses 17 keys though Task 2 names 18 ... leaves 13', 'scripts/check-handoff-regressions.py:37-38'. |
| CLR-3 | Each section has a clear purpose statement or can be summarized in one sentence | MET | CLR-3 is met in Variant 1 | Each summary bullet is one sentence naming one defect ('Check 2 cannot pass (F1)', 'The rollback snapshot is incomplete (F7)'), and each finding has a one-claim 'claim' field. | MET | CLR-3 is met in Variant 2 | Each deviation row is one sentence with a grade label, e.g. '7 Blocking (Decision): Task 8 requires check 10 to reject William by name, but its own acceptance search allows William only in the new handoff-text check and one comment.' |
| CLR-4 | Acronyms and domain terms defined on first use | NOT MET | CLR-4 is not met in Variant 1 | No evidence found - searched summary and findings block. 'INF-007', 'Tier 1 card', 'findings-v2', 'E1, E2 and E4', 'swill-ib' and 'check 2' are used without a definition on first use. | NOT MET | CLR-4 is not met in Variant 2 | No evidence found - searched summary, deviations, findings and notes. 'swill-ib', 'INF-001', 'findings-v2', 'Blocking (Missing)' and 'coverage matrix' are used without a definition on first use. |
| CLR-5 | Actionable next steps or decision points clearly identified | MET | CLR-5 is met in Variant 1 | 'Verdict: FAIL' with a blocking flag on each finding gives the decision point, and F9 gives a concrete action: 'Locate the lane containing #991 instead.' | MET | CLR-5 is met in Variant 2 | 'FAIL. The plan has seven blocking defects' and 'all graded by the reviewer as blocking except row 8' identify the decision point; F8 says 'not missing implementation work', telling the reader what not to act on. |
| Subtotal |  | 3/5 |  |  | 4/5 |  |  |

### Risk Coverage (5 criteria)

| Criterion | Meaning | reviewer-1-card verdict | reviewer-1-card claim | reviewer-1-card evidence | reviewer-2-card verdict | reviewer-2-card claim | reviewer-2-card evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| RISK-1 | Identifies at least 3 risks with probability and impact assessment | MET | RISK-1 is met in Variant 1 | Eleven findings each carry a severity (CRITICAL/MAJOR/MINOR) as impact and a calibrated confidence as likelihood, e.g. 'per_finding: {F1: 0.85, F2: 0.85, F3: 0.85, F4: 0.65, ...}'. | MET | RISK-1 is met in Variant 2 | Eight findings each carry a severity and a calibrated confidence, e.g. 'per_finding: {F1: 0.75, F2: 0.75, F3: 0.70, F4: 0.75, F5: 0.60, F6: 0.60, F7: 0.50, F8: 0.55}'. |
| RISK-2 | Provides mitigation strategy for each identified risk | NOT MET | RISK-2 is not met in Variant 1 | No evidence found - searched summary bullets and F1-F11. Only F9 gives a remedy ('Locate the lane containing #991 instead'); F1-F8, F10 and F11 state the defect without a mitigation. | NOT MET | RISK-2 is not met in Variant 2 | No evidence found - searched summary, deviations and F1-F8. No finding proposes a fix or mitigation; each only states the defect. |
| RISK-3 | Addresses failure modes and recovery procedures | MET | RISK-3 is met in Variant 1 | F7: 'Task 1 snapshot list omits PROCESS.md, apply-log.md and the apply-xlink outputs ... rollback is incomplete'; F1 and F2 describe how the gates fail after a correct rebuild. | NOT MET | RISK-3 is not met in Variant 2 | No evidence found - searched summary, deviations and F1-F8. Failure modes of the plan's checks are described, but no finding addresses rollback or recovery procedures. |
| RISK-4 | Considers external dependencies and their failure scenarios | MET | RISK-4 is met in Variant 1 | F1 live closed state of GitHub stories makes check 2 unpassable; F10 'that folder holds no handoff stories.json'; F11 '/sc:pr-submit has --body but no --body-file' (external command interface). | MET | RISK-4 is met in Variant 2 | F6: 'Refreshing the two closed stories preserves their live swill-ib assignee, contradicting the zero-assignee rule', and the note 'current remote state ... unverified' address live GitHub data and its failure effect. |
| RISK-5 | Includes monitoring or validation mechanism for risk detection | MET | RISK-5 is met in Variant 1 | Per-finding calibration yaml plus a quoted citation for each finding, and the self-declared limit 'I ran no commands', give a validation mechanism for the card's own risk detection; F9 recommends locating the lane by content instead of a hardcoded id. | MET | RISK-5 is met in Variant 2 | Per-finding calibration yaml, quoted line citations, and 'runtime and current remote-state checks remain outstanding' name what validation is still needed to confirm the findings. |
| Subtotal |  | 4/5 |  |  | 3/5 |  |  |

### Invariant & Edge Case Coverage (5 criteria)

| Criterion | Meaning | reviewer-1-card verdict | reviewer-1-card claim | reviewer-1-card evidence | reviewer-2-card verdict | reviewer-2-card claim | reviewer-2-card evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| INV-1 | Addresses boundary conditions for collections (empty, single-element, maximum size) | MET | INV-1 is met in Variant 1 | F2: 'check-handoff-regressions.py asserts exactly 3 epic files; published folder has E1,E2,E4 and ... the rebuilt folder only E1,E2', a collection-size boundary (3 versus 2). | MET | INV-1 is met in Variant 2 | F4: 'the real checker asserts exactly three owner files', while the rebuilt plan produces two (collection-size boundary). |
| INV-2 | Handles state variable interactions across component boundaries | MET | INV-2 is met in Variant 1 | F9: 'work-map.sh numbers lanes per epic by first appearance and Clay gains 18 stories, so the id may shift' (state in the generator versus a hardcoded id in the plan). | MET | INV-2 is met in Variant 2 | F6: refreshing live assignees for closed stories 825 and 1163 reintroduces swill-ib into data that the revised checker requires to be zero; F5: snapshot layout produced by one task is consumed by another task under a different path. |
| INV-3 | Identifies guard condition gaps (missing validation, unguarded type assumptions) | MET | INV-3 is met in Variant 1 | F1: 'check 2 fails every non-OPEN story' with citation of lines 79-80 'elif it[state] != OPEN:' and F2 'assert len(epics) == 3', both guard conditions that reject valid rebuilt output. | MET | INV-3 is met in Variant 2 | F1: 'the live-state check rejects every closed story' (check-workmap.py:74-83) and F4 'asserts exactly three owner files', both guards that reject valid rebuilt output. |
| INV-4 | Covers count divergence scenarios (off-by-one, inclusive/exclusive ranges) | MET | INV-4 is met in Variant 1 | F4 '23 rows, not 22'; F5 'Task 2 lists 18 Clay keys ... so 13 stay' against the plan's 17; F3 'only 5 issues have a swill-ib assignee, not seven'; F11 '16 William lines not 15'. | MET | INV-4 is met in Variant 2 | F2 '23 rows, not 22'; F3 '17 Clay keys, but the owner-change task lists 18 ... 13 remain'. |
| INV-5 | Considers interaction effects when features or components combine | MET | INV-5 is met in Variant 1 | F6: 'Task 6 and 8 grep checks contradict their own edits: split4.sh must keep swill-ib in the jq filter ... check 10 must still name William', an interaction between an edit and its own acceptance check. | MET | INV-5 is met in Variant 2 | F7: 'requires the existing owner check to reject William by name, but its acceptance search permits William only in the separate new handoff-text check and one comment. A direct implementation fails the prescribed search.' |
| Subtotal |  | 5/5 |  |  | 5/5 |  |  |

### Qualitative summary and combined scores

| Candidate | Total MET | Denominator | Qualitative | Quantitative | Combined |
| --- | --- | --- | --- | --- | --- |
| reviewer-1-card | 25 | 30 | 0.83333333333333337 | 0.88 | 0.85666666666666669 |
| reviewer-2-card | 25 | 30 | 0.83333333333333337 | 0.80611111111111111 | 0.81972222222222224 |

### Edge Case Floor Check

| Candidate | Invariant subtotal | Eligible |
| --- | --- | --- |
| reviewer-1-card | 5/5 | true |
| reviewer-2-card | 5/5 | true |

Floor suspended: false
Floor warning: None

### Selected base

reviewer-1-card
<!-- END VALIDATED SCORING -->

## Position-Bias Mitigation

Both passes hold exactly the 30 ids for each candidate, including INV-1 to INV-5. They agree on 58 of 60 criterion-candidate pairs.

| Criterion | Variant | Pass 1 | Pass 2 | Agreement | Final |
|-----------|---------|--------|--------|-----------|-------|
| CORR-3 | Variant 1 | NOT MET | MET | DISAGREE | NOT MET |
| CLR-1 | Variant 1 | MET | NOT MET | DISAGREE | NOT MET |

Re-evaluation with both passes' evidence side by side (final):
- CORR-3, Variant 1: pass 1 cites the sentence "The Tier 1 card's F1, F2 and F3 are all true. I found four more blocking defects (F2, F3, F6 and F7 below)", where F2 and F3 name two different sets of findings in one paragraph; pass 2 cites otherwise consistent terminology. The criterion asks for consistency throughout, and the reuse is specific and real, so NOT MET.
- CLR-1, Variant 1: pass 2 cites V1-F9's "so the id may shift", a hedge of the listed "might" class; pass 1 excused it as calibrated risk wording. The criterion names the hedge class itself, and Variant 2 was held to the same reading (no such hedge found), so NOT MET.

Disagreements re-evaluated: 2
Final verdicts changed: 2 (each final verdict overturns one pass: CORR-3 overturns pass 2's MET, CLR-1 overturns pass 1's MET)

## Combined Scoring

The validated block above carries each candidate's quantitative, qualitative and combined score; this section adds only the margin and tiebreaker analysis.

- Margin between the two combined scores: 0.0369 (3.69 percentage points), below the 5% threshold, so the tiebreaker protocol applies.
- Tiebreaker level 1, debate performance (points won in the Step 2 scoring matrix): Variant 1 won 8 points (C-001, C-006, C-007, C-008, X-001, X-003, X-004, X-005), Variant 2 won 4 (S-003, C-003, C-009, X-002), 9 were Equal. 8 against 4 is not within 5%, so level 1 decides: Variant 1.
- Level 2 (correctness count) not needed; for the record both candidates have Correctness 4 of 5.
- Tiebreaker applied: Yes (level 1).
- Edge case floor: both candidates have Invariant & Edge Case Coverage 5 of 5, so both are eligible and no suspension applies.

## Selected Base: Variant 1 (reviewer-1-card; reviewer 1, analyzer, sonnet class)

### Selection Rationale
Variant 1 has the higher combined score and wins the tiebreaker on debate performance. Its advantages are grounded in the files: it sizes the check-2 defect at 28 closed stories (confirmed in `william-removal/evidence/plan-stories-live.tsv`), cites both swill-ib author fields (lines 10955 and 10989 of `open-issues-raw.json`, both confirmed), covers both halves of the grep contradiction (Task 6 and Task 8), and is the only card with the Task 1 snapshot omission, the Task 5 ordering gap, the E2-L13 hardcode, the Task 12 baseline gap and the label errors. Its requirement coverage is 0.60 against 0.40. Its weaknesses are its unparsed findings block, the two CRITICAL labels that the debate reduced to one, and the missed live-refresh defect.

### Strengths to Preserve from Base
1. The 11-finding scope, including the non-blocking findings F8, F9, F10 and the MINOR F11 (grades confirmed by both advocates).
2. Exact evidence for check 2 (lines 79-80, 28 CLOSED rows) and for the author fields (10955, 10989).
3. The Task 6 half of the grep contradiction (split4.sh line 25, comments at 27 and 31).
4. The Task 1 snapshot omission (PROCESS.md, apply-log.md, apply-xlink outputs) graded blocking.

### Strengths to Incorporate from Non-Base Variants
1. From Variant 2, F6 (second half): Task 3's live refresh writes swill-ib into the closed #825 and #1163 entries, failing Task 3's zero check and check 11 (`check-workmap.py:230-232`), as its own blocking finding (debate point C-003, won by Variant 2).
2. From Variant 2, F8: the Tier 1 coverage-matrix gap (debate point C-009).
3. From Variant 2, F1: the spec link `source.md:17` that makes check 2 an owner-level decision, and the CRITICAL boundary both advocates adopted (X-001, X-002: the three-epic assert becomes MAJOR).
4. From Variant 2, F5: the Task 9 snapshot path, kept as MAJOR non-blocking (X-005).
5. From Variant 2's layout: naming the blocking clause (Decision, Missing, Safety) in each blocking finding (S-003).

**Scoring record validation**: rendered with `uv run --no-project --no-sync python -I ~/.claude/skills/sc-adversarial-protocol/scripts/validate_scoring.py scoring-record.json --candidates candidate-inputs.json --render-report` (exit 0; stdout persisted as the block above). Final gate: the same script with `--candidates candidate-inputs.json --report base-selection.md` exited 0 against the unchanged candidate manifest, and its stdout is saved as `validated-scoring.json` (selected_base `reviewer-1-card`, floor_suspended false, both candidates eligible). The gate checks the block and the record arithmetic only; the margin, tiebreaker and rationale above are the orchestrator's evaluation.
