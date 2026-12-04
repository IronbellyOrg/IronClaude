```yaml
contract_version: 1.9.0
status: partial          # convergence blocked by one HIGH unaddressed invariant; no citation dropped
mode: pre
tier_reached: 2
confidence_calibrated: 0.47   # calibrated T1 card (reviewer cards calibrated 0.84, 0.83, 0.89)
citations_total: 37
citations_revalidated: 37
citations_dropped: 0
citations_inferred: 0
citation_budget_policy: full_reread
coverage_degraded: parsed-sparse
```

# Reflection report: second pre-execution review of the issue 823 plan (regenerated package)

Plan: `.dev/tasks/to-do/TASK-WF-issueSummary-20261203-231929/TASK-WF-issueSummary-20261203-231929.md`
Source: `.dev/tasks/to-do/TASK-WF-issueSummary-20261203-231929/source.md`
Run directory: `.dev/reflect/pre-TASK-WF-issueSummary-20261203-231929-20261203232217/`
Full finding text, evidence and provenance: `adversarial/merged-verdict.md` (the one governing source for the findings; this report summarizes it).
First review of the superseded plan: `.dev/reflect/pre-TASK-WF-issueSummary-20261203-222116-20261203223100/REPORT.md` (the package it reviewed is archived at `.dev/tasks/archive/TASK-WF-issueSummary-20261203-222116/`).

## Result

The regenerated plan fixes all the first-review blocking findings (M-1 to M-4) and 11 of the 12 medium ones; the reviewers confirmed this plan line by plan line. It has 2 blocking defects, both in Task 9, 5 medium findings and 5 notes. `remediate.py route --blocking 2 --label-high 2 --medium 5 --regenerated-already` gives `surgical`. Caveats: reviewer 2 asked for class haiku but reported GPT-5.2; the calibrator class (opus) is also a requested reviewer class, so `calibrator_diversity` is degraded; one invariant (INV-004) is HIGH and unaddressed.

## Inferred requirements (Pass 2)

| INF id | Source line | Match result (containment, threshold 0.6) |
|---|---|---|
| INF-001 rewrite the runbook to the unified design with real captured steps | source.md:11 | none (0.53, Task 3); covered in substance |
| INF-002 settle the 14.1/14.2 versus 17 contradiction | source.md:11 | containment (0.83, Task 5) |
| INF-003 a merged PR must be named in the live-test record | source.md:11 | none (0.40, Task 6); not covered within a run (M2-1, M2-2) |
| INF-004 U5, U9, U11 wait for the Orca restart; three owner decisions open | source.md:11 | none (0.50, Task 6); covered in substance |
| INF-005 gate opens only on a non-NOT-RUN line or the owner's go | source.md:33 | containment (0.68, Task 6) |
| INF-006 each check sits in the task that owns the text | source.md:34 | none (0.43, Task 2); covered in substance |
| INF-007 the three architecture-reference lines cite section numbers | source.md:35 | none (0.40, Task 5); covered in Task 7 |
| INF-008 accept only a PR whose changed files include the runbook | source.md:36 | containment (0.63, Task 9) |

No inferred row was dropped. `coverage_pct` null, `coverage_pct_union` 0.375 (lexical), `S_dev_density` 0.625.

## Findings (summary; full text in `adversarial/merged-verdict.md`)

| id | grade | one line |
|---|---|---|
| M2-1 | Blocking (Missing) | Task 9 cannot finish inside a run: no pull request lists the runbook before anything is pushed, and the follow-up fallback has no task, owner or check |
| M2-2 | Blocking (Decision) | Task 9's "exactly one line naming a pull request" cannot pass: the record already names pull request 1027 at line 93 |
| M2-3 to M2-7 | Medium | Task 6's gate-test rationale is false; option (b) scope versus the dispatch.py check; the record's own line cites (lines 52, 94, 95); `"enabled": false` does not hold after a failed first run; dry run placed after the cron install |
| N2-1 to N2-5 | Note | wording, anchor and scope-sentence notes |

finding_counts: blocking 2, label_high 2, medium 5, note 5.

## Unaddressed invariants

INV-004 (HIGH, UNADDRESSED): giving the follow-up line to the coordinator in prose does not clear "the follow-up fallback had no task" (source.md:42), because the step has no check the plan can verify (see M2-1). Convergence was BLOCKED_BY_INVARIANTS (score 1.0, 17 of 17 diff points agreed); standard depth has no third round.

## Inferred-claim audit

- `citations_inferred: 0`; inferred-fraction 0 / 37 = 0.00. The evidence-validator re-read all 37 citations: 33 verified, 4 weak (rewritten before this report), 0 unfounded.

## Recommendations

### Recommendation R-001: Repair Task 9 on a copy (surgical route)
- **File:** `.dev/tasks/to-do/TASK-WF-issueSummary-20261203-231929/TASK-WF-issueSummary-20261203-231929.md`
- **Change:** replace Task 9 with a re-runnable task that finds the pull request by `gh pr diff <n> --repo IronbellyOrg/IronClaude --name-only`, adds exactly one line that starts "Runbook rewrite for issue 823:", and ends partial with `./artifacts/task9-pending.md` when no qualifying pull request exists; scope its acceptance count to that prefix and pin record line 93 (M2-1, M2-2).
- **Verifier:** the Wave 3 gate on the copy; the re-review resolves both blockers.
- **Linked findings:** M2-1, M2-2
- **Priority:** P0
