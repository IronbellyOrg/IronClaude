98fd51c3ddc71f9f667f5fbc4d94b7cae4c3445d 2dbeec166ed1d7f63784c21dab69cdff52c9ee05
T4.AC1 met ./artifacts/t4-body-check.md:3
T4.AC2 met ./artifacts/t4-lint.md:2
T4.AC3 met ./artifacts/t4-scope.md:21
T4.AC4 unmet F1.1 ./artifacts/t4-pr-body.md:37
T4.AC5 met ./progress.md:8
T4.AC6 met src/superclaude/commands/pr-submit.md:110
F1.1 sev=blocking trigger=B1 ac=T4.AC4 at=.dev/tasks/to-do/TASK-WF-issueSummary-20261227-045122/artifacts/t4-pr-body.md:37 anchor="with Met `yes`, `partly` or `no` matching the captured evidence" chk=y,n,n,n family=body-claims-submission fix=set REQ-1576004 to no and say it is not submitted yet first=A1 origin=new: the row says partly and submitted, nothing has been submitted
F2.1 sev=blocking trigger=B4 ac=scope at=.dev/tasks/to-do/TASK-WF-issueSummary-20261227-045122/artifacts/t4-tests.md:6 anchor="each with the same `--owner`." chk=n,n,n,y family=evidence-owner-id fix=rerun the four captures with the owner the brief writes first=A1 origin=new: captures were filed under the new package id
F3.1 sev=blocking trigger=B2 ac=scope at=.dev/tasks/to-do/TASK-WF-issueSummary-20261227-045122/artifacts/t4-pr-body.md:22 anchor=tests/pr_submit/test_pr_submit_template.py:85 chk=n,y,n,n family=stale-red-run-count fix=say the failing run was taken before the command test was added first=A1 origin=new: the description gives a red-run count that the delivered test file no longer produces
