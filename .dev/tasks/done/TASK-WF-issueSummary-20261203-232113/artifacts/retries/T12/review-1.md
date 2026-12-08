dd9b9c0d3bf1a67aee0ef1e2c29d7e0111b68c5e tree=n/a (diff base HEAD)
F1.1 sev=blocking trigger=B2 ac=T12.AC1 at=docs/designs/issue-watcher-setup.md:255-259 anchor=src/superclaude/cli/issue_watch/cli.py:160 chk=n,y,n,n family=runbook-step5-status fix=replace the status command with a read of the newest decision and cycle lines of audit.jsonl first=A1 origin=new: step 5 said status shows the cycle line with approvers_commit; it does not.
F1.2 sev=blocking trigger=B1 ac=T12.AC1 at=docs/designs/issue-watcher-setup.md:261-266 anchor="exact command for each" chk=y,n,n,n family=runbook-missing-commands fix=add the commands that create the test pull request first=A1 origin=new: step 6 had no command to create the test pull request.
F1.3 sev=blocking trigger=B1 ac=T12.AC2 at=docs/designs/issue-watcher-setup.md:581 anchor="the reason tables" chk=y,n,n,n family=ac2-reason-table-key fix=name approvers_source in the reason-table rows first=A1 origin=new: no reason-table line named the key.
F1.4 sev=blocking trigger=B2 ac=scope at=docs/designs/issue-watcher-setup.md:221 anchor=src/superclaude/cli/issue_watch/first_run.py:287 chk=n,y,n,n family=first-run-read-count fix=say the first-run check reads the list three times first=A1 origin=new: it said the first-run check reads once per run.
F2.1 sev=blocking trigger=B2 ac=T12.AC1 at=docs/designs/issue-watcher-setup.md:255-262 anchor=src/superclaude/cli/issue_watch/cycle.py:1339-1340 chk=n,y,n,n family=runbook-step5-halt-after-launch fix=put the unlisted issue first or run two cycles first=A1 origin=fix-induced: a cycle halts after the first would-launch, so the listed issue examined first hides the unlisted one.
F1.1 resolved
F1.2 resolved
F1.3 resolved
F1.4 resolved
