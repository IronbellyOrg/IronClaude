```yaml
contract_version: 1.9.0
status: partial
mode: pre
tier_reached: 2
confidence_calibrated: 0.77
citations_total: 17
citations_revalidated: 17
citations_dropped: 1
citations_inferred: 0
citation_budget_policy: full_reread
coverage_degraded: null
```

## In plain words

Background: a review of the plan to make the secret scanner catch six kinds of password it misses (issue 1741), before any code is changed.
What each answer does: No answer needed here; the coordinator is asked at plan approval.
Risks: run as written, the plan would refuse ordinary text to post in eight ways and miss two kinds of password, so the plan is rewritten first.

## Verdict

FAIL: 9 blocking findings, 2 medium, 2 notes. The full claim, plan lines and fix of each is in `adversarial/merged-verdict.yaml`.

| Finding | Grade | What is wrong | Plan lines |
|---|---|---|---|
| M1 | Blocking (Decision) | Quoted and underscore-joined names followed by "is" flag ordinary sentences | 55 |
| M2 | Blocking (Decision) | A leftover closing backtick defeats the list rule and the exemptions | 33-35, 57 |
| M3 | Blocking (Decision) | Grouped numbers and field names with digits are flagged | 35 |
| M4 | Blocking (Decision) | Quoted phrases after "is" and empty literals are flagged | 32, 43, 45 |
| M5 | Blocking (Decision) | The reference exemption looks only at how a value starts | 57 |
| M6 | Blocking (Decision) | Spaced or quoted field lists after the new names are flagged | 33, 55 |
| M7 | Blocking (Decision) | A value is read from a later line | 30, 55 |
| M8 | Blocking (Decision) | Prose after the new names cannot be told from a letters-only password | 45, 55 |
| M10 | Blocking (Decision) | An early comma before an escaped quote is missed | 32 |
| M9 | Medium | The quiet tests cover the new name shapes only with variable and placeholder values, not with ordinary sentences or field lists | 45, 64 |
| M11 | Medium | The pushed comparison log holds issue numbers | 74, 81-82 |
| M12 | Note | The first coverage matrix omits five instructions | 37, 47 |
| M13 | Note | Added scope is authorised by the coordinator's comment quoted in the plan | 20, 55 |

## Coverage

All five issue criteria and four inferred requirements map to a task: 5 of 5 parsed (coverage 1.0, union 1.0). The matrix is in `reflection-card.md`.

## Inferred requirements (Pass 2)

| id | Verbatim quote | Citation | Match result |
|---|---|---|---|
| INF-001 | "Make the shared scanner catch values with an early comma or semicolon, whether unquoted, quoted or in backticks." | source.md:21 | Task 1 |
| INF-002 | "It must not flag more ordinary prose or lists of field names than today." | source.md:21 | Tasks 1, 2, 3 |
| INF-003 | "The old and new scanner are to be compared on the saved list of issues, reporting only counts" | source.md:21 | Task 3 |
| INF-004 | "the only source file the issue allows changing" | source.md:29 | Constraints |

## How it was reviewed

One reviewer card by the orchestrator (blind grade 0.77, below 0.85, so a second round ran), two reviewer agents on different model classes (blind grades 0.82 and 0.72), and a debate between them with a probe for edge cases (convergence 0.80, blocked by open probe items that M2, M3, M6, M7 and M8 carry). M6, M7, M8 and M10 come from the probe and were not debated by both sides. The class of the plan's author was not resolved, so independence from it is weaker than usual.

## Recommendation

Rebuild the plan with every fix above and run the combined rule on the made-up cases and the saved issues before approval.

## Grounding Gaps

One citation was dropped: finding reviewer-1 F3 cited source.md line 22, which is blank. The finding stands on plan line 35; the sentence it meant is on line 21.
