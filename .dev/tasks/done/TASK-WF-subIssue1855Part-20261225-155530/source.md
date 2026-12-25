Sub-issue 1855 (part 1 of 8 of issue 1673, the claim pre-check experiment): write the analysis plan .dev/eval-workspaces/exp-claim-preflight/plan.md exactly as @.dev/issues/1673/sub-issues/01-analysis-plan.md asks, from the rules in @.dev/brainstorms/20261225-135601-issue-1673-claim-preflight/merged-requirements.md and the layouts in @.dev/brainstorms/20261225-135601-issue-1673-claim-preflight/design-spec.md. Why: the rules of the experiment must be on record before any past claim is looked at. Scope: only plan.md in the new experiment folder plus the task package; no program code, no collection, nothing under src/ or .claude/. Record the answers to open points 1, 2, 3 and 6 as 'Decide's answer, not an owner decision; the owner may overrule before the first hash' and point 5 as the coordinator's answer (the coordinator session runs the two collections). Point 4 (the named person who settles reader disagreements) is not answered yet: leave it as the one open field. Hard limit: the last step, writing the plan's sha256 hash into progress.md (the first fingerprint), must be its own final task that is NOT run until the coordinator sends the owner's answer to point 4; every task before it must be completable without it. Include the failing-first check of the sub-issue (the hash check fails on a copy with one character changed).

## Revision 1

- Replaces package: TASK-WF-subIssue1855Part-20261225-145401 (archived under .dev/tasks/archive/TASK-WF-subIssue1855Part-20261225-145401/)
- Review report: .dev/reflect/pre-subIssue1855Part-20261225145915/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 2

- Replaces package: TASK-WF-subIssue1855Part-20261225-154400 (archived under .dev/tasks/archive/TASK-WF-subIssue1855Part-20261225-154400/)
- Review report: .dev/reflect/rereview-subIssue1855Part-20261225-154400/review-2.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 3

- Replaces package: TASK-WF-subIssue1855Part-20261225-155010 (archived under .dev/tasks/archive/TASK-WF-subIssue1855Part-20261225-155010/)
- Review report: .dev/reflect/rereview-TASK-WF-subIssue1855Part-20261225-155010/review-3.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
- route: medium
