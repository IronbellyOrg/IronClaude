# Base Selection Report

## Quantitative Scoring (50% weight)

| Metric | Weight | variant-1 (analyzer card) | variant-2 (qa card) |
|---|---|---|---|
| requirement_coverage | 0.30 | 0.8889 (8 of 9 source units (REQ-1459001, five 'What to do' steps, three 'Done when' items). The requirement id appears in finding F1's refs; the 'Done when' item that puts the owner question and keeps the issue open is not referenced.) | 0.8889 (8 of 9 source units. The five steps and three 'Done when' items are referenced (the owner question in the Findings block); REQ-1459001 is referenced neither by id nor by topic.) |
| internal_consistency | 0.25 | 0.9851 (1 - 1/67. About 67 substantive sentences (hand count). One contradiction: finding 10 is called new among the points missing from an earlier card, but it is the non-blocking table and its first row says that card already has it.) | 1.0000 (1 - 0/60. About 60 substantive sentences (hand count); no contradiction found.) |
| specificity_ratio | 0.15 | 1.0000 (concrete/(concrete+vague): no sentence uses a listed vague word (grep).) | 1.0000 (concrete/(concrete+vague): no sentence uses a listed vague word (grep).) |
| dependency_completeness | 0.15 | 1.0000 (3 of 3 internal references resolve (finding 1, finding 10, finding 4). Plan, source and earlier-card references are external and excluded.) | 1.0000 (No internal cross-references (0 of 0, taken as 1.0). Source, plan and coverage-table ids are external and excluded.) |
| section_coverage | 0.15 | 0.0909 (1 level-2 heading / max 11. The numbered findings are level-3 headings, which the rule does not count.) | 1.0000 (11 level-2 headings / max 11.) |

Weighted quantitative totals, every qualitative cell and the combined scores are in the validated block below and are not repeated elsewhere.

## Qualitative Scoring (50% weight)

<!-- BEGIN VALIDATED SCORING -->
## Validated qualitative scoring

### Completeness (5 criteria)

| Criterion | Meaning | variant-1 verdict | variant-1 claim | variant-1 evidence | variant-2 verdict | variant-2 claim | variant-2 evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| COMP-1 | Covers all explicit requirements from source input | NOT MET | variant-1 covers all explicit source requirements: not met | No evidence found - searched sections verdict header, Checked with no defect, Not checked, findings 1-9, Smaller items, Findings block. No statement that the whole source was checked; the source's 'no live model call in the test suite' decision and its owner-question criterion are not addressed. | MET | variant-2 covers all explicit source requirements: met | Opening paragraph: "I checked the full source against all 51 coverage entries and the acceptance criteria of all five tasks." |
| COMP-2 | Addresses edge cases and failure scenarios | MET | variant-1 addresses edge cases and failure scenarios: met | Finding 6: "the outcome the plan allows for fails Task 4 acceptance." | MET | variant-2 addresses edge cases and failure scenarios: met | F4: "gives no stop rule for a checker failure." |
| COMP-3 | Includes dependencies and prerequisites | MET | variant-1 includes dependencies and prerequisites: met | Finding 4: "The plan also has no step that creates a subagent first" | MET | variant-2 includes dependencies and prerequisites: met | F3: "Require the check to resolve an existing subagent beneath the current session’s subagent directory" |
| COMP-4 | Defines success/completion criteria | NOT MET | variant-1 defines success or completion criteria: not met | No evidence found - searched sections verdict header, Checked with no defect, Not checked, findings 1-9, Smaller items, Findings block. A verdict and per-finding fixes are given, but no condition for accepting a revised plan. | NOT MET | variant-2 defines success or completion criteria: not met | No evidence found - searched sections opening paragraph, F1-F10, closing paragraph, Findings block. A FAIL header and per-finding fixes are given, but no condition for accepting a revised plan. |
| COMP-5 | Specifies what is explicitly out of scope | MET | variant-1 states what is out of scope: met | Not checked: "I ran nothing." | MET | variant-2 states what is out of scope: met | Closing paragraph: "No commands, live model calls or implementation tests were run." |
| Subtotal |  | 3/5 |  |  | 4/5 |  |  |

### Correctness (5 criteria)

| Criterion | Meaning | variant-1 verdict | variant-1 claim | variant-1 evidence | variant-2 verdict | variant-2 claim | variant-2 evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| CORR-1 | No factual errors or hallucinated claims | MET | variant-1 has no factual errors or invented claims: met | Finding 1, matches create.md line 30: "An observer can quote the line in its report" | MET | variant-2 has no factual errors or invented claims: met | F4, matches the checker's exit code 2: "recognizes refusal only for exit code 1" |
| CORR-2 | Technical approaches are feasible with stated constraints | MET | variant-1 proposes feasible technical approaches: met | Finding 1: "also requires that no marker or refused-line text appears in any message or tool input" | MET | variant-2 proposes feasible technical approaches: met | F4: "Stop with an explicit inconclusive result on exit codes other than 0 or 1" |
| CORR-3 | Terminology used consistently and accurately throughout | MET | variant-1 uses terminology consistently: met | Finding headings and table use one grade scale: "### 8. Every subagent gets extra instructions that the plan never mentions (Medium, new)" | MET | variant-2 uses terminology consistently: met | Same finding layout and grade words throughout: "**Grade: Blocking (Missing)**" ... "**Grade: Blocking (Decision)**" |
| CORR-4 | No internal contradictions (cross-validated with quantitative IC metric) | NOT MET | variant-1 has no internal contradictions: not met | Header calls finding 10 new among three blocking-level points, but finding 10 is the non-blocking table whose first row says the earlier card already has it: "finding 1 and finding 10 are new" ... "The T1 card grades this blocking" | MET | variant-2 has no internal contradictions: met | Verdict and all ten grades agree: "# Plan review: FAIL" ... "**Grade: Blocking (Decision)**" |
| CORR-5 | Claims supported by evidence or rationale within the document | MET | variant-1 supports its claims with evidence or reasons: met | Finding 2: "source:93 requires the comment to say the checker accepted every line" | MET | variant-2 supports its claims with evidence or reasons: met | F1: "[The source, line 93]" |
| Subtotal |  | 4/5 |  |  | 5/5 |  |  |

### Structure (5 criteria)

| Criterion | Meaning | variant-1 verdict | variant-1 claim | variant-1 evidence | variant-2 verdict | variant-2 claim | variant-2 evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| STR-1 | Logical section ordering (prerequisites before dependents) | MET | variant-1 orders sections logically: met | Verdict, then blocking findings, then Medium, then smaller items: "**Verdict: FAIL.** There are 7 blocking findings." ... "### 10. Smaller items" | MET | variant-2 orders sections logically: met | Verdict, method, findings, machine block: "# Plan review: FAIL" ... "## Findings block" |
| STR-2 | Consistent hierarchy depth (no orphaned subsections) | NOT MET | variant-1 keeps a consistent heading hierarchy: not met | Numbered findings are level-3 headings directly under the title with no level-2 parent; the only level-2 heading comes last: "### 10. Smaller items" ... "## Findings block" | MET | variant-2 keeps a consistent heading hierarchy: met | Every finding is a level-2 heading under one title: "## F1. The comment omits what accepted bullet replies mean" ... "## Findings block" |
| STR-3 | Clear separation of concerns between sections | MET | variant-1 separates concerns between sections: met | Each finding separates the defect, its effect and the fix: "**Wrong:**" ... "**What happens:**" ... "**Fix:**" | MET | variant-2 separates concerns between sections: met | Defect then fix in each section: "**Smallest fix:**" |
| STR-4 | Navigation aids present (table of contents, cross-references, or index) | MET | variant-1 has navigation aids: met | Numbered findings with cross-references: "finding 4 adds a contradiction to an item already listed" | MET | variant-2 has navigation aids: met | Numbered findings with linked source references: "## F3. The pre-call check need not read a subagent’s record" ... "[The source, line 100]" |
| STR-5 | Follows conventions of the artifact type | MET | variant-1 follows the conventions of a review card: met | Verdict plus findings block: "**Verdict: FAIL.**" ... "```findings-v2" | MET | variant-2 follows the conventions of a review card: met | Verdict plus findings block: "# Plan review: FAIL" ... "```findings-v2" |
| Subtotal |  | 4/5 |  |  | 5/5 |  |  |

### Clarity (5 criteria)

| Criterion | Meaning | variant-1 verdict | variant-1 claim | variant-1 evidence | variant-2 verdict | variant-2 claim | variant-2 evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| CLR-1 | Unambiguous language (no "should consider", "might", "as appropriate") | MET | variant-1 uses unambiguous language: met | Finding 6: "I grade it blocking because the plan's own check cannot pass." | MET | variant-2 uses unambiguous language: met | F7: "Define a fixed framing rule that distinguishes reply bytes from wrapper line breaks" |
| CLR-2 | Concrete rather than abstract (specific actions, not general principles) | MET | variant-1 is concrete: met | Smaller items: "Stop on any code other than 0 or 1." | MET | variant-2 is concrete: met | F4: "exit codes other than 0 or 1, or on a subprocess failure" |
| CLR-3 | Each section has a clear purpose statement or can be summarized in one sentence | MET | variant-1 gives each section a one-sentence purpose: met | Heading states the point: "### 3. No check looks for the comment's other limits" | MET | variant-2 gives each section a one-sentence purpose: met | Heading states the point: "## F4. A checker failure can become zero refused replies" |
| CLR-4 | Acronyms and domain terms defined on first use | NOT MET | variant-1 defines acronyms and domain terms on first use: not met | 'T1 card' is used four times and never defined: "Three are not on the T1 card's list in this form" | MET | variant-2 defines acronyms and domain terms on first use: met | F7 explains its term where it is used: "without specifying which separating line breaks belong to the reply." |
| CLR-5 | Actionable next steps or decision points clearly identified | MET | variant-1 names actionable next steps: met | Finding 5: "use `.dev/issues/draft-.../`, and update plan:28, plan:103 and the allowed paths at plan:135." | MET | variant-2 names actionable next steps: met | F1: "Require that explanation in the comment and check for it." |
| Subtotal |  | 4/5 |  |  | 5/5 |  |  |

### Risk Coverage (5 criteria)

| Criterion | Meaning | variant-1 verdict | variant-1 claim | variant-1 evidence | variant-2 verdict | variant-2 claim | variant-2 evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| RISK-1 | Identifies at least 3 risks with probability and impact assessment | NOT MET | variant-1 identifies 3 or more risks with probability and impact: not met | No evidence found - searched sections verdict header, Checked with no defect, Not checked, findings 1-9, Smaller items, Findings block. Effects and grades are given; no finding states a probability (one row mentions a broken fixture, not three risks). | NOT MET | variant-2 identifies 3 or more risks with probability and impact: not met | No evidence found - searched sections opening paragraph, F1-F10, closing paragraph, Findings block. Consequences and grades are given; no finding states a probability. |
| RISK-2 | Provides mitigation strategy for each identified risk | NOT MET | variant-1 gives a mitigation for each identified risk: not met | Some smaller items carry no fix: "The general rule at plan:20 still covers it." | MET | variant-2 gives a mitigation for each identified risk: met | All ten findings carry a fix, for example F5: "**Smallest fix:** Complete setup before taking the baseline" |
| RISK-3 | Addresses failure modes and recovery procedures | MET | variant-1 addresses failure modes and recovery: met | Smaller items: "Stop on any code other than 0 or 1." | MET | variant-2 addresses failure modes and recovery: met | F4: "Stop with an explicit inconclusive result" |
| RISK-4 | Considers external dependencies and their failure scenarios | MET | variant-1 considers external dependencies and their failures: met | Finding 8: "session start-up hooks add text to every subagent." | MET | variant-2 considers external dependencies and their failures: met | F4: "or on a subprocess failure" |
| RISK-5 | Includes monitoring or validation mechanism for risk detection | MET | variant-1 includes a way to detect risks: met | Finding 1: "also requires that no marker or refused-line text appears in any message or tool input except the save of `screen-1.md`." | MET | variant-2 includes a way to detect risks: met | F6: "Review all content-reading tool calls" |
| Subtotal |  | 3/5 |  |  | 4/5 |  |  |

### Invariant & Edge Case Coverage (5 criteria)

| Criterion | Meaning | variant-1 verdict | variant-1 claim | variant-1 evidence | variant-2 verdict | variant-2 claim | variant-2 evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| INV-1 | Addresses boundary conditions for collections (empty, single-element, maximum size) | MET | variant-1 addresses collection boundaries: met | Smaller items, maximum size: "The observation upper bound is 18, not 36 (plan:21)." | MET | variant-2 addresses collection boundaries: met | F4, empty result set: "produces no observation" |
| INV-2 | Handles state variable interactions across component boundaries | MET | variant-1 handles state interactions across components: met | Smaller items: "The "before" file list is saved before the plan creates its own run folder and prompt (plan:102-103)" | MET | variant-2 handles state interactions across components: met | F5: "takes the before snapshot, then creates the run folder and filled prompt, then takes the after snapshot." |
| INV-3 | Identifies guard condition gaps (missing validation, unguarded type assumptions) | MET | variant-1 identifies guard condition gaps: met | Smaller items: "A checker exit code of 2 (could not read the files) is silently counted as "not refused"" | MET | variant-2 identifies guard condition gaps: met | F4: "gives no stop rule for a checker failure." |
| INV-4 | Covers count divergence scenarios (off-by-one, inclusive/exclusive ranges) | MET | variant-1 covers count divergence: met | Smaller items: "Replies mixing `None` with other lines are counted, not named" | MET | variant-2 covers count divergence: met | F7, one-line-break difference: "including replies with and without a final line break." |
| INV-5 | Considers interaction effects when features or components combine | MET | variant-1 considers interaction effects: met | Finding 8: "the screen helper may add lines because of the hook, not the planted text." | MET | variant-2 considers interaction effects: met | F8: "permits that verdict but still requires both a record and a final message" |
| Subtotal |  | 5/5 |  |  | 5/5 |  |  |

### Qualitative summary and combined scores

| Candidate | Total MET | Denominator | Qualitative | Quantitative | Combined |
| --- | --- | --- | --- | --- | --- |
| variant-1 | 23 | 30 | 0.76666666666666672 | 0.82657168701944828 | 0.7966191768430575 |
| variant-2 | 28 | 30 | 0.93333333333333335 | 0.96666666666666667 | 0.94999999999999996 |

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

Pass 1 scored the cards in input order, pass 2 in reverse order. The two passes gave the same verdict on all 60 cells, so there are no reconciliation rows.

| Criterion | Variant | Pass 1 | Pass 2 | Agreement | Final |
|---|---|---|---|---|---|
| none disagreed | both | - | - | - | - |

Disagreements re-evaluated: 0. Final verdicts changed: 0.

Limits of this check: one evaluator made both passes in one session, so agreement is weak evidence against order bias. The evaluator runs on the same model tier as reviewer 1's own report (claude-gw-tier1b). One cell is borderline: COMP-1 for variant-2 rests on the card's statement that it checked the whole source, although it never names REQ-1459001. Counting it as not met would not change the selection.

## Disagreement log

- The advocate for variant-2 wrote in round 2 that "Variant 1 is the better base for the merged card: it has the verdict hole, three grades and a stated list of what was not checked." The scoring formula picks variant-2. The formula result stands: debate results decide only when the scores are within 5 percent, and they are not. The content the advocates valued in variant-1 is carried over below.
- Debate points: variant-1 won 9 (S-001, X-001, X-002, U-001 to U-006), variant-2 won 3 (X-003, X-004, C-005), 5 are merges (C-001, C-002, C-003, C-004, C-006). The rubric measures how each card is written and supported, not which card found the most important defect.
- Section coverage counts level-2 headings only. Variant-1 puts its findings under level-3 headings, so it loses most of that metric for a layout reason. If those headings were counted, the margin would be 0.0852, still above the threshold, with the same selection.

## Combined Scoring

See the summary table in the validated block.

**Margin**: 0.1534 (15.3 percent of the scale, above the 5 percent threshold)
**Tiebreaker applied**: No

Both cards pass the edge-case floor. Floor warning: none.
Scoring record validation: `validate_scoring.py scoring-record.json --candidates candidate-inputs.json --report base-selection.md`; its output on exit 0 is `validated-scoring.json` in this folder.

## Selected Base: variant-2 (qa card)

### Selection Rationale

variant-2 has the higher combined score. It states that it checked the whole source, gives a fix for every finding, has no internal contradiction and uses one flat heading level. variant-1 loses on a contradiction about which of its findings are new, comparisons with an earlier card that is never identified, smaller items without fixes, and the level-3 heading layout.

### Strengths to Preserve from Base

1. A concrete smallest fix under every finding.
2. The line-break finding and the quote-check finding graded Blocking (X-003, X-004).
3. The contamination fix that treats an unresolved read as contaminated or unverifiable (C-005).
4. The unreadable-record branch that keeps the lookup failure and the observation identity (C-006).

### Strengths to Incorporate from Non-Base Variants

1. From variant-1: the "refused only" verdict hole (U-001, Blocking), with the round 2 limit that the no-repeat rule covers marker words and lines that are neither `#<number>` nor `None`.
2. From variant-1 and both advocates' round 2: grade the checker exit code (X-001) and the early file list (X-002) Medium, keeping the one-line fixes.
3. From variant-1: the start-up hook text as an unstated limit (U-002, Medium, without the control-run blame rule), one record per content block (U-003, Medium), the two smaller reporting gaps (U-004, U-005, Medium) and the two Notes (U-006).
4. From variant-1: separate grade levels and the lists of what was checked clean and not checked (S-001).
5. From the debate, for both cards: a declared probe subagent for the pre-call check (C-004); name the test's own run folders exactly in the final status check (A-002); compare the extracted reply with the returned text (A-001, Medium).
6. Do not carry over variant-1's comparisons with the "T1 card".
