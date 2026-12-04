# Revision 1 log

- old package: TASK-WF-issueSummary-20261203-222101
- new package: TASK-WF-issueSummary-20261203-231305
- old plan sha256: 4982ef99d02b83cc98490699ee261dbd2733f51343f7250dc9cc909926354dde
- review report: .dev/reflect/pre-issuesummary-20261203223840/REPORT.md
- finding_counts: {"blocking": 3, "label_high": 0, "medium": 5, "note": 5}

## Fix map

## Fix map

```fixmap-v1
{"id": "MF-1", "action": "applied", "reason": "Task 11 now writes ./artifacts/t11-owner-commands.md with the owner-run gh api PUT commands, body files and read-back checks instead of an apply-script dry run and digest, and the Constraints bullet, both acceptance bullets and the Task 12 runbook step were aligned to it."}
{"id": "MF-2", "action": "applied", "reason": "Task 10 now creates the /.github/CODEOWNERS @ironbelly line with a test and acceptance that fail when either line is removed, and Task 1 tests a CODEOWNERS-only pull request under both forms with a matching acceptance bullet."}
{"id": "MF-3", "action": "applied", "reason": "Task 11 acceptance now runs tests/org_rulesets plus tests/docs/test_branch_protection_rulesets.py, and Form A updates the other-repos templates and that test in the same change, with the owner-commands file naming the changed templates."}
```
