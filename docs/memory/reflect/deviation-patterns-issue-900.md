# Reflect deviation patterns: issue-900

## pre-TASK-WF-issueSummary-20261203-222101-20261203223840 (UC-1, issue watcher approvers list moved to a protected repo file, plan review)
- Verdict partial (tier 2, convergence 0.73 below 0.80, calibrated 0.73): 3 Blocking, 5 Medium, 5 Note on a 13-task plan; nothing ran, so no Regression.
- Recurring plan-defect class: a ruleset or branch-protection change planned through `scripts/apply_org_rulesets.py`, which only creates rulesets and refuses a repo that already holds the IronClaude ones; an owner-run update of an existing ruleset is the manual `gh api --method PUT` route in `docs/developer-guide/branch-protection.md`.
- Recurring plan-defect class: a change to `.github/rulesets/protect-master.json` is pinned by `tests/docs/test_branch_protection_rulesets.py` (other-repos files must equal it, count 0) as well as `tests/org_rulesets`; a task acceptance that runs only one suite misses the other.
- Recurring plan-defect class: a CODEOWNERS rule for a protected path with no owner for the CODEOWNERS file itself leaves the protection removable in two pull requests.
- Recurring plan-defect class: a new GitHub read that asks for a `text` field meets `tests/issue_watch/test_no_text.py`, which flags `text` in a `query=` argument over a fixed builder list.
- Reflect mechanics: a task-list summary used as the spec has no R/REQ/SPEC ids, so Pass 1 finds none and `coverage_degraded: parsed-sparse` forces tier 2; the calibrator rated both reviewers' blocking grades one level high where the plan states the limit in its own Constraints.
