# Reflect report: pre-execution audit of the regenerated issue 1271 plan (UC-1, run 2)

```yaml
contract_version: 1.9.0
status: success
mode: pre
tier_reached: 2
confidence_calibrated: 0.80
citations_total: 170
citations_revalidated: 170
citations_dropped: 0
citations_inferred: 0
citation_budget_policy: full_reread
coverage_degraded: parsed-sparse
```

Spec: `.dev/tasks/to-do/TASK-WF-designSpec-20261211-173328/source.md` (352 lines; the design spec plus the revision requirements at lines 335 to 352). Plan: `.dev/tasks/to-do/TASK-WF-designSpec-20261211-173328/TASK-WF-designSpec-20261211-173328.md` (15 tasks, 6 phases). It replaces the first plan, whose review is `.dev/reflect/pre-designSpec-20261211143553/REPORT.md`. Output directory: `.dev/reflect/pre-designSpec-20261211173519/`.

## Verdict

All nine repairs of the first review are in the plan. **Two blocking findings remain**, both in the evaluation design, plus 5 medium findings and 13 notes. Counts: `blocking 2, label_high 0, medium 5, note 13`.

Method: Tier 1 card (calibrated 0.75), forced to Tier 2 by `parsed-sparse` (17 parsed IDs against 52 inferred rows). Panel with two reviewers (analyzer on sonnet, qa on haiku; calibrated 0.83 and 0.83). Adversarial merge converged at 0.92, judged by an opus-class agent. The evidence validator re-read 170 items and dropped none.

Limits: two reviewers, not three (anthropic-only panel). The haiku reviewer's self-reported model name does not match its pin (identity unverified). The plan changed once between the Tier 1 card and the panel (the named teardown check), and the run was started again on the final text so the snapshot matches.

## Blocking findings

### Deviation D-001: Task 13's acceptance can fail in an allowed outcome

- **Location:** plan:285 (acceptance), with plan:281 and :284
- **Spec section:** source.md:245 and :343 (adopt the matrix, adopt the cheapest competitor, or record NO ADOPTION); source.md:297 holds the opposing "red on both trees" wording
- **Evidence:** the acceptance demands R3 and R5 red on `T-pre1274` and on M3, but the decision rule adopts on "or" and allows NO ADOPTION when the matrix does not detect, so a faithfully recorded result fails the check.
- **Classification:** necessary deviation needed (a conflict inherited from the spec, resolvable in the plan: the revision at 343 governs)
- **Default remediation:** record the observed verdicts against the pre-registered expectation, feed them to the decision rule, and list contradicted expectations under Deviations (repair M1 of the merged verdict).

### Deviation D-002: the competitor test ALT-c can never earn detection credit

- **Location:** plan:171 (Task 7 validity rule 3), plan:277 (Task 13, ALT-c)
- **Spec section:** source.md:237 and :246 (ALT-c may detect and be selected), :343
- **Evidence:** rule 3 credits a red only when the receipts show the relay started a `sweep run` child; ALT-c stubs `run_sweep` and starts no child, so the competitor branch of the adoption rule can never fire and the matrix wins by default.
- **Classification:** drift (the plan's rule excludes an arm the spec says may win)
- **Default remediation:** give ALT-c its own in-process signature record and read its tree conditions from A1's T0 cell (repairs M2-a, M2-b and M2-c).

The exact edits for D-001 and D-002 are in the "Repair list" of `.dev/reflect/pre-designSpec-20261211173519/adversarial/adversarial/merged-output.md`; all four old-text anchors match the plan exactly once.

## Medium findings (recorded, not repaired in this cycle)

- **M3** Mutant M2 sets `delivery` to `"open"`, so T0 goes red on M2 and the tree is HARNESS_BLOCKED (inherited from the spec; no named decision rests on M2).
- **M4** The rejected-line self-check calls `Row.check_receipts()` directly and does not prove the teardown calls it. plan:127.
- **M5** A captured host row whose objective is `COORD-IronClaude` would change the project-Run counts of R3 and R5. plan:263.
- **M7** The shipped-file list is outside Task 13's acceptance list, and a competitor outcome's shipped set is not named. plan:281, :284.
- **M13** "Detects on the same targets" is an empty set when the matrix detects on neither tree. plan:281.

## Notes

13 notes: Task 15 has no NO ADOPTION skip line of its own; stale size numbers; the adoption rule is copied into eval.md after E2 and E3 results (the rule itself is frozen in the spec); a wrong "restated in 7.3" pointer; matcher attributions (INF-003, 017, 018, 020, 023, 039); two review-inventory gaps; two card-level claims rejected.

## Coverage

| Measure | Value |
|---|---|
| Parsed IDs matched | 7 of 17, `coverage_pct` 0.4118 (R-1 to R-10 covered by substance, not by ID) |
| Union (parsed + inferred) | 52 of 69, `coverage_pct_union` 0.7536 |
| `S_dev_density` | 0.2464 |
| Unmapped (union) | R-1 to R-10, INF-001, INF-025, INF-026, INF-041, INF-042, INF-045, INF-051 |

## Inferred requirements (Pass 2)

52 inferred rows (`artifacts/inferred-rows.json`): the 43 rows of run 1 (their cited lines are unchanged) and 9 rows from the revision section. The validator matched 52 of 52 quotes to their cited lines; none dropped. The matcher's task attributions are word-overlap only; hand-checked corrections are in the merged verdict (rows MA-1 to MA-5).

## Inferred-claim audit

- `citations_inferred: 0`
- Inferred-fraction: `0 / 170` = 0.00

## Recommendations

### Recommendation R-001: Apply the four edits of repairs M1 and M2 to the plan

- **File:** `.dev/tasks/to-do/TASK-WF-designSpec-20261211-173328/TASK-WF-designSpec-20261211-173328.md`
- **Change:** workflow Wave 4R, surgical route: reword Task 13's second acceptance bullet; give ALT-c an in-process evidence record in Tasks 7 and 13.
- **Verifier:** re-review of the changed lines; `finding_counts.blocking` is 0.
- **Linked deviation(s):** D-001, D-002
- **Priority:** P0
