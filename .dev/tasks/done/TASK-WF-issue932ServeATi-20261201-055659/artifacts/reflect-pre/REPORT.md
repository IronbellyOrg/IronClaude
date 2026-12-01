review: 2 of 3

# Re-review of TASK-WF-issue932ServeATi-20261201-055659 (transcribed by the coordinator from the reviewer's return message)

Scope: changed lines plus prior blockers (the first review is in `../prior-findings.md` and the archived package's `artifacts/reflect-pre/REPORT.md`). One read-only `reflect-reviewer` agent; no calibrator, no evidence-validator agent, no Tier 2 ensemble.

Verdict: PASS.

Prior blockers: B1 resolved (`every = {}` is bound before use, so a broken rules entry still gives the same 400 and tier mode off is unchanged). B2 resolved (the named-model test scripts a cooling-down 429 on `claude-opus-5-5`; with the header the request moves to `claude-sonnet-5-5` and is answered 200, without it the 429 comes back with only `claude-opus-5-5` called).

finding_counts: {blocking: 0, label_high: 0, medium: 1, note: 2}

## Follow-up candidates (Medium, never repaired by workflow)

- M6: the Task 1 audit-line check reads `rules["access"]["allowed"]`, but `access` is None when `tier_problem` is set. Place the check after the tier is found.
- Carried from review 1 and not rechecked: M1 (tie-break can route an agent naming an in-role model through an out-of-role tier), M2 (no test for the agent-header broken-entry case or the health payload), M3 ("base integration" and the pull request are not in the plan), M4 (the 2b claim), M5 (README lines 710-711 and 729-735).

## Notes

- N7: the "only opus called" assertion depends on request order; assert the new calls only or run the no-header request first.
- N8: the review tags (B1)/(B2) remain in plan text.

## Findings block

```findings-v1
{"prior": "B1", "status": "resolved"}
{"prior": "B2", "status": "resolved"}
{"id": "M6", "grade": "medium", "location": "plan Task 1, _forward_tier bullet", "summary": "audit line check reads rules[\"access\"][\"allowed\"] but access is None when tier_problem is set; place it after the tier is found"}
{"id": "N7", "grade": "note", "location": "plan Task 2, named-model bullet", "summary": "only-opus-called assertion depends on request order"}
{"id": "N8", "grade": "note", "location": "plan Task 1 and Task 2 acceptance", "summary": "review tags (B1)/(B2) left in plan text"}
```
