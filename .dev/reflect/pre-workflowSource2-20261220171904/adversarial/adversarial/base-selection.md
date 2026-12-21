# Base Selection: reviewer-card merge (second review)

## Quantitative Scoring (50% weight)

Computed by `/tmp/rt1479-quant3.py` into `quant-metrics.json` (deterministic). RC counts the plan's 12 tasks a card names, by "Task N" or by a plan line it cites; IC = 1 - contradictions / claims (Variant 1: its "Eighteen of the 19 listed are fixed" contradicts its rows 4, 6 and 7); SR = finding rows and bullets with a file:line anchor / all rows and bullets; DC = resolved internal references / all (every "row N" reference resolves); SC = top-level sections / the most in either card.

| Metric | Weight | reviewer-1-analyzer-sonnet | reviewer-2-qa-haiku |
|--------|--------|----------------------------|---------------------|
| Requirement coverage (RC) | 0.30 | 0.4167 (Tasks 4, 5, 8, 9, 12) | 0.3333 (Tasks 4, 5, 6, 12) |
| Internal consistency (IC) | 0.25 | 0.9375 | 1.0 |
| Specificity ratio (SR) | 0.15 | 0.5625 | 0.2857 |
| Dependency completeness (DC) | 0.15 | 1.0 | 1.0 |
| Section coverage (SC) | 0.15 | 0.75 | 1.0 |
| **quant_score** | | **0.7063** | **0.6929** |

## Qualitative Scoring (50% weight)

The block below is rendered by `validate_scoring.py --render-report` from `scoring-record.json` and is the only authoritative record of the 30 criteria, the subtotals, the totals, the combined scores and eligibility.

<!-- BEGIN VALIDATED SCORING -->
## Validated qualitative scoring

### Completeness (5 criteria)

| Criterion | Meaning | reviewer-1-analyzer-sonnet verdict | reviewer-1-analyzer-sonnet claim | reviewer-1-analyzer-sonnet evidence | reviewer-2-qa-haiku verdict | reviewer-2-qa-haiku claim | reviewer-2-qa-haiku evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| COMP-1 | Covers all explicit requirements from source input | MET | COMP-1 is met in reviewer-1-analyzer-sonnet | Header: 'I cross-checked each of D-001 to D-021 against a task and its acceptance check' | MET | COMP-1 is met in reviewer-2-qa-haiku | Adherence summary: 'Spec units audited: 45 (38 coverage rows, the omitted shape-model instruction, the design's 6 acceptance rows)' |
| COMP-2 | Addresses edge cases and failure scenarios | MET | COMP-2 is met in reviewer-1-analyzer-sonnet | Row 5: a fresh HOME may ask for a login no session can answer; row 10: a left-open handle blocks ready | MET | COMP-2 is met in reviewer-2-qa-haiku | Row 4: the /exit send of G01 Step 8 must end LIVE exited; row 3: a lagging build |
| COMP-3 | Includes dependencies and prerequisites | MET | COMP-3 is met in reviewer-1-analyzer-sonnet | Row 1: Task 4's acceptance depends on test_release_testing_build_template.py:1770; row 8: the shared workspace | MET | COMP-3 is met in reviewer-2-qa-haiku | Row 1: Task 4 depends on common.sh parse_flags and refuse; row 2: Task 12 depends on the G01 fixtures |
| COMP-4 | Defines success/completion criteria | MET | COMP-4 is met in reviewer-1-analyzer-sonnet | Header: 'Total deviations: 10 (4 Blocking, 4 Medium, 2 Note)' | MET | COMP-4 is met in reviewer-2-qa-haiku | Header: 'Verdict: FAIL' |
| COMP-5 | Specifies what is explicitly out of scope | MET | COMP-5 is met in reviewer-1-analyzer-sonnet | Notes: 'Not checked: the real Coder workspace and Orca'; 'Not checked: the full text of the G07, G10, G14, G15 and G09 Step 13 step files' | MET | COMP-5 is met in reviewer-2-qa-haiku | Notes: 'The unchanged waiver rules and the all-human-row rule are preserved by the source and design (Design:111); not findings' |
| Subtotal |  | 5/5 |  |  | 5/5 |  |  |

### Correctness (5 criteria)

| Criterion | Meaning | reviewer-1-analyzer-sonnet verdict | reviewer-1-analyzer-sonnet claim | reviewer-1-analyzer-sonnet evidence | reviewer-2-qa-haiku verdict | reviewer-2-qa-haiku claim | reviewer-2-qa-haiku evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| CORR-1 | No factual errors or hallucinated claims | NOT MET | CORR-1 is not met in reviewer-1-analyzer-sonnet | Calibrator: row 7 only partly holds (plan:181 does tie the version to a staging commit) and row 5's location is Task 8, not Task 5 | MET | CORR-1 is met in reviewer-2-qa-haiku | Calibrator: 'All five rows hold' (common.sh:92-93, :77-80; run-test.sh:51, :75) |
| CORR-2 | Technical approaches are feasible with stated constraints | MET | CORR-2 is met in reviewer-1-analyzer-sonnet | Row 2 fix: 'anchor the grep, for example \\[PERSON\\]'; row 1 fix: 'put the new entry before scripts/record.sh' | NOT MET | CORR-2 is not met in reviewer-2-qa-haiku | No evidence found: searched sections Deviations, Adherence summary, Notes; the calibrator noted 'Card gives no explicit fixes' |
| CORR-3 | Terminology used consistently and accurately throughout | NOT MET | CORR-3 is not met in reviewer-1-analyzer-sonnet | Rows 8 to 10 are risk-only yet labelled Drift (calibrator) | NOT MET | CORR-3 is not met in reviewer-2-qa-haiku | Rows 3 and 4 are graded Blocking but labelled MEDIUM (calibrator) |
| CORR-4 | No internal contradictions (cross-validated with quantitative IC metric) | NOT MET | CORR-4 is not met in reviewer-1-analyzer-sonnet | Header 'Eighteen of the 19 listed are fixed' contradicts rows 4, 6 and 7 (calibrator) | MET | CORR-4 is met in reviewer-2-qa-haiku | Counts agree: 'Total deviations: 5 (4 blocking, 1 note)' matches rows 1 to 5 |
| CORR-5 | Claims supported by evidence or rationale within the document | MET | CORR-5 is met in reviewer-1-analyzer-sonnet | Every Deviations row carries file:line evidence (row 1: test_release_testing_build_template.py:1770) | MET | CORR-5 is met in reviewer-2-qa-haiku | Every Deviations row carries file:line evidence (row 1: common.sh:86-108, :77-80) |
| Subtotal |  | 2/5 |  |  | 3/5 |  |  |

### Structure (5 criteria)

| Criterion | Meaning | reviewer-1-analyzer-sonnet verdict | reviewer-1-analyzer-sonnet claim | reviewer-1-analyzer-sonnet evidence | reviewer-2-qa-haiku verdict | reviewer-2-qa-haiku claim | reviewer-2-qa-haiku evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| STR-1 | Logical section ordering (prerequisites before dependents) | MET | STR-1 is met in reviewer-1-analyzer-sonnet | Order: Deviations, Adherence summary, Notes | MET | STR-1 is met in reviewer-2-qa-haiku | Order: Deviations, Adherence summary, Coverage of the first review's corrections, Notes |
| STR-2 | Consistent hierarchy depth (no orphaned subsections) | MET | STR-2 is met in reviewer-1-analyzer-sonnet | One heading level (##) under one title; no orphaned subsection | MET | STR-2 is met in reviewer-2-qa-haiku | One heading level (##) under one title; no orphaned subsection |
| STR-3 | Clear separation of concerns between sections | MET | STR-3 is met in reviewer-1-analyzer-sonnet | Notes keep unchecked items apart from the Deviations table | MET | STR-3 is met in reviewer-2-qa-haiku | The correction-coverage section is separate from the Deviations table |
| STR-4 | Navigation aids present (table of contents, cross-references, or index) | MET | STR-4 is met in reviewer-1-analyzer-sonnet | Cross-references: 'The half of D-003 the plan did not fix'; 'D-003 the exception (finding 1)' | MET | STR-4 is met in reviewer-2-qa-haiku | Cross-references: 'Incomplete: D-004 (reused setup execution missing, finding 2)' |
| STR-5 | Follows conventions of the artifact type | MET | STR-5 is met in reviewer-1-analyzer-sonnet | Follows the reflect-reviewer Output Format: header fields, Deviations table, Adherence summary, Notes | MET | STR-5 is met in reviewer-2-qa-haiku | Follows the reflect-reviewer Output Format, with an added correction-coverage section |
| Subtotal |  | 5/5 |  |  | 5/5 |  |  |

### Clarity (5 criteria)

| Criterion | Meaning | reviewer-1-analyzer-sonnet verdict | reviewer-1-analyzer-sonnet claim | reviewer-1-analyzer-sonnet evidence | reviewer-2-qa-haiku verdict | reviewer-2-qa-haiku claim | reviewer-2-qa-haiku evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| CLR-1 | Unambiguous language (no "should consider", "might", "as appropriate") | NOT MET | CLR-1 is not met in reviewer-1-analyzer-sonnet | Row 5: 'that check could be unreachable'; Notes: 'I expect more' | MET | CLR-1 is met in reviewer-2-qa-haiku | Rows state outcomes directly, e.g. row 4: 'A correct run cannot meet both acceptance conditions' |
| CLR-2 | Concrete rather than abstract (specific actions, not general principles) | MET | CLR-2 is met in reviewer-1-analyzer-sonnet | Row 2 names the exact line and command (G01-routing-help.md:28, PERSONAS.md) | MET | CLR-2 is met in reviewer-2-qa-haiku | Row 1 names the exact helper lines (common.sh:92-93, :77-80) |
| CLR-3 | Each section has a clear purpose statement or can be summarized in one sentence | MET | CLR-3 is met in reviewer-1-analyzer-sonnet | Each section can be summarized in one sentence (findings, counts, unchecked items) | MET | CLR-3 is met in reviewer-2-qa-haiku | Each section can be summarized in one sentence (findings, counts, coverage, limits) |
| CLR-4 | Acronyms and domain terms defined on first use | NOT MET | CLR-4 is not met in reviewer-1-analyzer-sonnet | Codes used without definition: 'D-003', 'INF-003', 'sessions_open' | NOT MET | CLR-4 final verdict for reviewer-2-qa-haiku | Re-read: the coverage summary lists D-NNN ids, 'Tier C' and 'G01 Step 5' with no definition |
| CLR-5 | Actionable next steps or decision points clearly identified | MET | CLR-5 is met in reviewer-1-analyzer-sonnet | Every row ends with 'Fix: ...' naming the change | NOT MET | CLR-5 is not met in reviewer-2-qa-haiku | No evidence found: searched sections Deviations, Adherence summary, Notes; rows name affected actions but no next step |
| Subtotal |  | 3/5 |  |  | 3/5 |  |  |

### Risk Coverage (5 criteria)

| Criterion | Meaning | reviewer-1-analyzer-sonnet verdict | reviewer-1-analyzer-sonnet claim | reviewer-1-analyzer-sonnet evidence | reviewer-2-qa-haiku verdict | reviewer-2-qa-haiku claim | reviewer-2-qa-haiku evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| RISK-1 | Identifies at least 3 risks with probability and impact assessment | NOT MET | RISK-1 is not met in reviewer-1-analyzer-sonnet | No evidence found: searched sections Deviations, Adherence summary, Notes; severities are given but no probability | NOT MET | RISK-1 is not met in reviewer-2-qa-haiku | No evidence found: searched sections Deviations, Adherence summary, Notes; no probability assessment |
| RISK-2 | Provides mitigation strategy for each identified risk | MET | RISK-2 final verdict for reviewer-1-analyzer-sonnet | Re-read: each row's Fix names the change that removes the risk it describes, e.g. row 8 | NOT MET | RISK-2 is not met in reviewer-2-qa-haiku | No evidence found: searched sections Deviations, Adherence summary, Notes; no mitigation per risk |
| RISK-3 | Addresses failure modes and recovery procedures | MET | RISK-3 is met in reviewer-1-analyzer-sonnet | Row 5: login failure mode with the G17 SKIP fallback; row 10: recovery by close | MET | RISK-3 is met in reviewer-2-qa-haiku | Row 4: the exited failure mode of the /exit send |
| RISK-4 | Considers external dependencies and their failure scenarios | MET | RISK-4 is met in reviewer-1-analyzer-sonnet | Row 8: the shared workspace and coder update as an external dependency | MET | RISK-4 is met in reviewer-2-qa-haiku | Row 3: the template build lagging the staging head |
| RISK-5 | Includes monitoring or validation mechanism for risk detection | MET | RISK-5 is met in reviewer-1-analyzer-sonnet | Row 1: Task 4's pytest acceptance is the validation mechanism that fails; row 9: the grep check | MET | RISK-5 is met in reviewer-2-qa-haiku | Row 3: plan:190's head= check is the validation mechanism, and it checks the wrong commit |
| Subtotal |  | 4/5 |  |  | 3/5 |  |  |

### Invariant & Edge Case Coverage (5 criteria)

| Criterion | Meaning | reviewer-1-analyzer-sonnet verdict | reviewer-1-analyzer-sonnet claim | reviewer-1-analyzer-sonnet evidence | reviewer-2-qa-haiku verdict | reviewer-2-qa-haiku claim | reviewer-2-qa-haiku evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| INV-1 | Addresses boundary conditions for collections (empty, single-element, maximum size) | NOT MET | INV-1 is not met in reviewer-1-analyzer-sonnet | No evidence found: searched sections Deviations, Adherence summary, Notes; no empty or single-element case | NOT MET | INV-1 is not met in reviewer-2-qa-haiku | No evidence found: searched sections Deviations, Adherence summary, Notes; no empty or single-element case |
| INV-2 | Handles state variable interactions across component boundaries | MET | INV-2 is met in reviewer-1-analyzer-sonnet | Row 8: the run file on one host against sessions on the shared workspace | MET | INV-2 is met in reviewer-2-qa-haiku | Row 2: the workspace restart empties /tmp, so fixtures made before it are gone |
| INV-3 | Identifies guard condition gaps (missing validation, unguarded type assumptions) | MET | INV-3 is met in reviewer-1-analyzer-sonnet | Row 2: the unanchored PERSON grep matches PERSONAS.md | MET | INV-3 is met in reviewer-2-qa-haiku | Row 1: parse_flags rejects every flag outside its fixed list |
| INV-4 | Covers count divergence scenarios (off-by-one, inclusive/exclusive ranges) | MET | INV-4 is met in reviewer-1-analyzer-sonnet | Row 1: the last-two-entries position check; row 7: 12 hex against 40 hex | NOT MET | INV-4 is not met in reviewer-2-qa-haiku | No evidence found: searched sections Deviations, Adherence summary, Notes; no count divergence |
| INV-5 | Considers interaction effects when features or components combine | MET | INV-5 is met in reviewer-1-analyzer-sonnet | Row 6: SKILL.md:82 and refs/run.md:12 disagree once group rows are live | MET | INV-5 is met in reviewer-2-qa-haiku | Row 1: the new script combined with the shared common.sh helpers; row 4: '; exit' combined with the idle check |
| Subtotal |  | 4/5 |  |  | 3/5 |  |  |

### Qualitative summary and combined scores

| Candidate | Total MET | Denominator | Qualitative | Quantitative | Combined |
| --- | --- | --- | --- | --- | --- |
| reviewer-1-analyzer-sonnet | 23 | 30 | 0.76666666666666672 | 0.70625000000000004 | 0.73645833333333344 |
| reviewer-2-qa-haiku | 22 | 30 | 0.73333333333333328 | 0.6928571429 | 0.71309523811666664 |

### Edge Case Floor Check

| Candidate | Invariant subtotal | Eligible |
| --- | --- | --- |
| reviewer-1-analyzer-sonnet | 4/5 | true |
| reviewer-2-qa-haiku | 3/5 | true |

Floor suspended: false
Floor warning: None

### Selected base

reviewer-1-analyzer-sonnet
<!-- END VALIDATED SCORING -->

## Position-Bias Mitigation

Pass 1 evaluated reviewer 1 then reviewer 2; Pass 2 evaluated reviewer 2 then reviewer 1. Two criterion-variant pairs disagreed and were re-evaluated with both pieces of evidence (recorded under `reconciliation` in `scoring-record.json`):

| Criterion | Variant | Pass 1 | Pass 2 | Agreement | Final |
|-----------|---------|--------|--------|-----------|-------|
| CLR-4 | reviewer-2-qa-haiku | NOT MET | MET | no | NOT MET (the coverage summary lists D-NNN ids, "Tier C" and "G01 Step 5" with no definition) |
| RISK-2 | reviewer-1-analyzer-sonnet | MET | NOT MET | no | MET (each row's fix removes the risk it describes, e.g. row 8) |

Disagreements found: 2. Verdicts changed from either pass: 2 (one per pair, back to Pass 1's verdict).

## Combined Scoring

The combined scores are in the authoritative block above (0.7365 against 0.7131). The margin is 0.0234, below 0.05, so the tiebreaker applies:

- Level 1 (debate points won, `debate-transcript.md` scoring matrix): reviewer 1 six points (S-002, C-004, C-005, C-006, X-001, A-001), reviewer 2 three points (S-001, C-002, C-003); four points merged or shared. Reviewer 1 wins at level 1; levels 2 and 3 are not needed.
- Tiebreaker applied: yes (level 1). It agrees with the higher combined score.

## Selected Base: reviewer-1-analyzer-sonnet (Variant 1)

- Selection rationale: its four Blocking rows are acceptance checks the plan cannot pass against today's files, each re-read by both advocates and the calibrator (rows 1 to 4 hold); every row names a fix; it alone shows D-017 still broken at `SKILL.md:82` and `refs/run.md:12`; it carries the wider risk surface (risk coverage 4 against 3).
- Strengths to preserve: rows 1 to 4 (Blocking), rows 5 and 6 (Medium), the fixes of every row, the "Not checked" notes.
- Strengths to incorporate from reviewer 2: row 1 (the new script cannot reuse `parse_flags` and `refuse`; with the value-less `--shell` sub-point, A-003), row 2 (the reused fixture steps are never run; widened to G02 Step 3, G04 Step 3 and G17 Step 4), row 4 (`LIVE idle` against `LIVE exited`), the substance of row 3 merged into row 7 as one Medium row, and the per-correction coverage section corrected to 14 of 19 fixed.
- Weaknesses to fix in the base: withdraw "Eighteen of the 19 listed are fixed"; relabel rows 8 to 10 as risk notes outside the four deviation categories (row 8 a design gap); row 5's location is Task 8; row 6's fix deletes the pin instead of moving it (INV-004).
