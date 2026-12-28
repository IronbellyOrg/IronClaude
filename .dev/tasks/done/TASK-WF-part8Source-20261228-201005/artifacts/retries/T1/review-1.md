de8251372d1af205cba39346f038225f29368f15 3e50698e0cdce0f48973abde113b1a99a4485f2f
T1.AC1 met, T1.AC2 unmet (F1.1), T1.AC3 to T1.AC9 met; citations as returned by the reviewer.
F1.1 sev=blocking trigger=B1 ac=T1.AC2 at=tests/pr_submit/test_detection_contract.py:618 anchor="tracked files laid out like a bare repository at `.dev/pr-monitor`" chk=y,n,n,n family=missing-case-test fix=add the tracked bare-layout test first=start origin=new: one of the listed cases has no test.
F1.2 sev=blocking trigger=B3 ac=scope at=tests/pr_submit/test_contract_setup_pr_submit_integration.py:94 anchor=git-init-call chk=n,n,y,n family=test-git-env fix=drop GIT_ variables from both git init calls first=A1 origin=new: the new git init calls inherit the caller's GIT_ variables.
