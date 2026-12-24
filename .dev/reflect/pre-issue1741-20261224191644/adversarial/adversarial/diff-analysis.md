# Diff Analysis: plan review card Comparison

## Metadata

- Generated: 2026-12-24T19:24:49Z
- Variants compared: 2 (Variant 1 = reviewer-1, analyzer; Variant 2 = reviewer-2, qa)
- Total differences found: 23
- Categories: structural (2), content (8), contradictions (2), unique (8), shared assumptions (3)
- Written by: the debate orchestrator itself, not a separate analytical agent
- Focus: correctness, coverage, deviation-classification

"Plan" is `TASK-WF-issueSummary-20261224-191452.md`; "spec" is `source.md` beside it. Card findings are written V1-F1, V2-F1 and so on. Blind-calibrated confidence: V1-F1 0.88, V1-F2 0.88, V1-F3 0.87, V1-F4 0.85, V1-F5 0.72; V2-F1 0.80, V2-F2 0.50, V2-F3 0.65, V2-F4 0.90. The examples were traced in `rule-trace.md`.

A finding that only one card reports appears twice on purpose: once as a content difference (C, a coverage gap: is it real, and what grade?) and once as a unique contribution (U). Only S, C, X and A points count toward convergence.

## Structural Differences

| # | Area | Variant 1 | Variant 2 | Severity | Level |
|---|------|-----------|-----------|----------|-------|
| S-001 | Wording and presentation of the Deviations table | Four columns; each row carries a made-up example and a fix in plain words | Six columns with separate Evidence column and full paths; no worked example for F1 and no explicit fix in any row | Low | L1 |
| S-002 | Organization of deviation classes | No class column; says classes are "not applicable before execution" | A Category column with a class on every row | Medium | L2 |

## Content Differences

| # | Topic | Variant 1 Approach | Variant 2 Approach | Severity | Level |
|---|-------|--------------------|--------------------|----------|-------|
| C-001 | Name shapes accepted with the word "is" (plan:55) | V1-F1 Blocking (Decision): quoted and underscore-joined names with "is" newly flag prose | Silent | High | L3 (guard) |
| C-002 | Field list inside a code span (plan:33-35) | V1-F2 Blocking (Decision): the closing backtick defeats the name-list rule | Silent | High | L3 (boundary) |
| C-003 | A digit means "not a list" (plan:35) | V1-F3 Blocking (Decision): grouped numbers such as 128,000 are newly flagged; fix: keep strictly grouped numbers quiet | V2-F1 Blocking (Decision): short field lists with a digit-bearing name are newly flagged; no fix given | High | L3 (validation rule) |
| C-004 | Quoted commands and empty literals (plan:32, 35, 55) | V1-F4 Medium: a command in a code span, null and None are newly flagged | Silent | Medium | L3 (guard) |
| C-005 | Reference exemption tests only the start of a value (plan:57) | V1-F5 Medium: a value that starts like a reference and goes on stays missed | Silent | Medium | L3 (guard) |
| C-006 | Comparison prints issue numbers and per-issue verdicts (plan:74, 82) | Silent; says only that the comparison cannot prove safety | V2-F2 Blocking (Decision), labelled MEDIUM: the spec says "reporting only counts" (spec:21) | Medium | L2 |
| C-007 | Coverage matrix completeness | Not raised; says all 5 requirements are mapped | V2-F3 Note: five spec spans are not in the matrix of the Tier 1 card | Low | L2 |
| C-008 | Three added shapes: authorised or drift? (plan:20) | Uses the added scope as authority in F1; notes it could not check the comment against GitHub | V2-F4 Note: authorised expansion | Low | L2 |

## Contradictions

| # | Point of Conflict | Variant 1 Position | Variant 2 Position | Impact | Level |
|---|-------------------|--------------------|--------------------|--------|-------|
| X-001 | Is every requirement mapped? | "Requirements audited: 5. All are mapped to tasks." | "The coverage matrix omits five requirement-bearing spans"; 11 spec units audited, not 5 | Medium | L2 |
| X-002 | Do deviation classes apply before execution? | "Deviation classes: not applicable before execution." | "Authorized expansion: 1, Necessary deviation: 0, Drift: 3, Regression: 0." | Medium | L2 |

## Unique Contributions

| # | Variant | Contribution | Value Assessment |
|---|---------|--------------|------------------|
| U-001 | 1 | V1-F1, quoted and underscore-joined names with "is" | High |
| U-002 | 1 | V1-F2, field list inside a code span | High |
| U-003 | 1 | V1-F4, quoted commands and literals | Medium |
| U-004 | 1 | V1-F5, reference exemption on the start of a value | Medium |
| U-005 | 1 | The quiet tests at plan:45 and plan:64 cover none of F1 to F3, so the plan's own checks would pass | High |
| U-006 | 2 | V2-F2, issue numbers in the comparison output | Medium |
| U-007 | 2 | V2-F3, spans missing from the coverage matrix | Low |
| U-008 | 2 | V2-F4, authorised expansion recorded | Low |

## Shared Assumptions

| A-NNN | Assumption | Source Agreement | Impact | Status | Level |
|-------|------------|------------------|--------|--------|-------|
| A-001 | [SHARED-ASSUMPTION] A new false alarm on a made-up text breaks REQ-1741001 and must be fixed in the plan; it may not instead be accepted and written down as a known limit, even though the 687 saved issues show no increase | Both cards grade new false alarms Blocking | High | UNSTATED, promoted | L2 |
| A-002 | [SHARED-ASSUMPTION] Quieting these shapes (validation rule change) opens no new miss of a real password. For example, allowing digits inside a name list would also quiet a short password with an early comma and a digit, which REQ-1741001 says must be caught | Both cards treat the false alarm as fixable without cost | High | UNSTATED, promoted | L3 |
| A-003 | [SHARED-ASSUMPTION] "Ordinary prose or lists of field names" (spec:46) covers every shape the cards list: grouped numbers, commands in code spans, JSON null, Python None | Both cards cite REQ-1741001 for all of them | Medium | UNSTATED, promoted | L2 |

Stated, not promoted: the saved-issue comparison does not prove safety on other text (Variant 1, Deviations section, last lines; Variant 2, Notes). Contradicted: none.

## Summary

- Total structural differences: 2
- Total content differences: 8
- Total contradictions: 2
- Total unique contributions: 8
- Total shared assumptions surfaced: 4 (UNSTATED: 3, STATED: 1, CONTRADICTED: 0)
- Highest-severity items: C-001, C-002, C-003, A-001, A-002
- Points that count toward convergence: 15 (S 2, C 8, X 2, A 3)
- Similarity check: far above the 10 percent floor, so the debate runs
