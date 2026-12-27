98fd51c3ddc71f9f667f5fbc4d94b7cae4c3445d
family=body-claims-submission: a row claiming an event that has not happened. search: grep -n -i -E "submitted|opened|merged" t4-pr-body.md. before:
34:| REQ-1576001: A pull request opened through `/sc:pr-subm
37:| REQ-1576004: The pull request goes through `/sc:pr-subm
63:- [ ] Opened with `/sc:pr-submit --monitor 3` on `Ironbel
family=evidence-owner-id: search: grep -n "^raw:" t4-body-check.md t4-lint.md t4-sync.md t4-tests.md. before:
t4-body-check.md:6:raw: .dev/evidence/TASK-WF-issueSummary-20261227-045122/t4-bo
t4-lint.md:6:raw: .dev/evidence/TASK-WF-issueSummary-20261227-045122/t4-lint-202
t4-sync.md:6:raw: .dev/evidence/TASK-WF-issueSummary-20261227-045122/t4-sync-202
t4-tests.md:6:raw: .dev/evidence/TASK-WF-issueSummary-20261227-045122/t4-tests-2
family=stale-red-run-count: search: grep -n "failed, " t4-pr-body.md. before:
22:| New tests fail without the script and pass with it | ran | VERIFIED | Without the script: 4 failed, 1 passed (the p
after: body-claims-submission: REQ-1576004 row is now no, not submitted yet
after: evidence-owner-id: all four raw lines name the owner the plan writes
after: stale-red-run-count: the row now says before the command file test was added
