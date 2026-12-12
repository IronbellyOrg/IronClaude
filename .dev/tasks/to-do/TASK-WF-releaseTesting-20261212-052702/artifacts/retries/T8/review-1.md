1b6542399df7427e3b60a8ba8aed1d1a037c0d73 tree=059cd4344a6997528aafd4096fe8f46ecf999690
T8.AC1 met @tests/skills/test_release_testing_promote.py:653
T8.AC2 met @tests/skills/test_release_testing_promote.py:767
T8.AC3 met @tests/skills/test_release_testing_promote.py:749
F1.1 sev=blocking trigger=B4 ac=scope at=src/superclaude/skills/sc-release-testing-protocol/scripts/promote.sh:482 anchor=".dev/designs/20261210-release-testing/design.md:85 step 1 Refusal column: gh_failed" chk=n,n,n,y family=token-set fix=refuse gh_failed (not git_failed) in step 1 and wherever a git or gh command fails; the design lists only git_old and gh_failed as generic tokens covers="Where this plan and the design differ, the design wins" first=A1 origin=new: step 1 refuses git_failed where the design says gh_failed (orchestrator read design.md:16 and :85)
F1.2 sev=blocking trigger=B2 ac=scope at=src/superclaude/skills/sc-release-testing-protocol/scripts/promote.sh:395 anchor=src/superclaude/skills/sc-release-testing-protocol/scripts/promote.sh:368 "at most RELEASE_TESTING_POLL_BOUND seconds" chk=n,y,n,n family=ci-bound fix=measure the bound against elapsed time (SECONDS) so poll runtime counts toward the bound first=A1 origin=new: the loop counts attempts, so the real wait can exceed the stated bound and the message "after waiting 1800 seconds" can be untrue
F1.3 sev=blocking trigger=B1 ac=scope at=src/superclaude/skills/sc-release-testing-protocol/scripts/promote.sh:574 anchor="Every step reads first and prints `already_final` when its work is done" chk=y,n,n,n family=already-final fix=print already_final open_pr pr=<n> in cmd_run when find_pr finds an OPEN pull request, and assert step 2 on a rerun first=A1 origin=new: step 2 prints nothing on a rerun when the pull request already exists
F1.4 sev=note ac=scope at=src/superclaude/skills/sc-release-testing-protocol/scripts/promote.sh:350 chk=n,n,n,n family=test-env: optional stderr line when the poll-script override is used
F1.5 sev=note ac=T8.AC1 at=src/superclaude/skills/sc-release-testing-protocol/scripts/promote.sh:426 chk=n,n,n,n family=test-gap: optional test of a head that moves between the CI wait and the merge
F1.1 resolved
F1.2 resolved
F1.3 resolved
