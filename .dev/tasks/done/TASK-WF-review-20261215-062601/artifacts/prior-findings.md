<!-- SC:REFLECT:RESULT status: partial mode: pre tier_reached: 2 -->

```yaml
contract_version: 1.9.0
status: partial          # forced: the evidence validator dropped 2 citations (plan:112 in F-01, SKILL.md:79 in F-08)
mode: pre
tier_reached: 2
confidence_calibrated: 0.73   # T1 card 0.59, reviewer cards 0.73 and 0.69; the highest reviewer-card score is reported, the T1 card drove the escalation
citations_total: 102
citations_revalidated: 100
citations_dropped: 2
citations_inferred: 0
citation_budget_policy: full_reread
coverage_degraded: parsed-sparse
```

# Reflect report (UC-1, pre-execution): plan TASK-WF-review-20261215-053617 against its spec (the /sc:post-release conformance review, issue 1386)

Spec: `.dev/tasks/to-do/TASK-WF-review-20261215-053617/source.md`. Plan: `.dev/tasks/to-do/TASK-WF-review-20261215-053617/TASK-WF-review-20261215-053617.md`. Output: `.dev/reflect/pre-review-20261215054010/`.

## Verdict

FAIL on the plan as written: 2 Blocking, 9 Medium, 4 Note findings (finding_counts blocking 2, label_high 0, medium 9, note 4), 3 card findings dropped as unsupported. The merged review is `adversarial/merged-review.md`; the debate artifacts are in `adversarial/adversarial/`. Convergence 0.926 (25 of 27 diff points). No fallback path was used (`merge_method: adversarial`, `adversarial_unavailable: false`).

## Coverage

Pass 1 found 0 labelled requirement IDs; Pass 2 inferred 17 rows (INF-001 to INF-017, one per finding of the review). `coverage_pct` is null (no parsed rows); `coverage_pct_union` is 1.0 (every row maps to at least one task; INF-017 is only partly code, its second half is an owner re-read). The full matrix with verbatim quotes and citations is in `t1-card.md`.

## Inferred requirements (Pass 2)

See `t1-card.md`, section "Coverage matrix": 17 rows, each with a verbatim quote and a spec line citation (lines 101 to 117). None was dropped by the evidence validator.

## Findings (merged, graded by consequence)

Blocking: F-01 (acceptance checks of Tasks 2, 3 and 9 name tests in files that later tasks create; the citation for Task 8, plan:112, did not hold and is dropped), F-02 (Task 9 and plan:20 forbid any command or brief from calling /sc:post-release, against the plan's own issue 1374 constraint).
Medium: F-03 to F-11 (see `adversarial/merged-review.md`). Note: F-12 to F-15. Probe-only: P-1 (the N5 abort rule and the N7a playbook sentence have no test).
The Medium and Note findings are follow-up candidates: by the workflow rule they start no fix pass and are not written into the plan.

## Grounding Gaps

None (`grounding-gaps.yaml` is empty).

## Inferred-claim audit

citations_inferred 0 of 102: no `[INFERRED]` claim.

## Recommendations

### Recommendation R-1: Create each test file in the first task that needs it (F-01)
Change Task 2 to create `tests/skills/test_post_release_manifest.py` with the template case, Task 3 to create `tests/skills/test_post_release_contract.py` with the additive-diff rule pins, and Tasks 6, 7, 9 and 11 to extend those files; verify by reading that no acceptance check names a file a later task creates.

### Recommendation R-2: Replace the caller ban with the spec's statement (F-02)
In plan:20 and Task 9, say that the never-as-worker list does not guard a governed work agent's brief or a nested call and that the supported caller is a person's own session (directly or through a command that person ran); drop "so no command or brief may call it" and the matching phrase pins of Tasks 11 and 12.

### Recommendation R-3: Carry the Medium findings into the implementation (F-03 to F-11, P-1)
Apply the fixes of the Medium findings while implementing, and log each in `.dev/issues/1386/progress.md` (the plan text is not changed for them).

<!-- Wave 7 promotion does not apply to UC-1. -->
