b1dc4b187311d9aaad95ebdcabb329640354b05e a5a4f396a1266d2dcf199fef65a941e09240dec3
T5.AC1 met tests/skills/test_issue_research_runner.py:774
T5.AC2 met tests/skills/test_issue_research_runner.py:803
T5.AC3 met tests/skills/test_issue_research_runner.py:813
T5.AC4 met tests/skills/test_issue_research_runner.py:823
T5.AC5 met tests/skills/test_issue_research_runner.py:831
T5.AC6 met .dev/issues/1104/research/run.py:1151
F1.1 sev=blocking trigger=B4 ac=scope at=.dev/issues/1104/research/run.py:1025 anchor="A record is finished when it succeeded, or when a reply was still invalid after the one allowed retry; every other outcome, `unavailable` included, is not finished." chk=n,y,n,y family=script-failure-as-refusal fix=raise Unfinished when a check script exits with any code other than 0 or 1, and test exit 2 first=A1 origin=new: a script failure is saved as a finished, failed record and never retried.
F1.2 sev=minor trigger=none ac=scope at=.dev/issues/1104/research/run.py:981 anchor="Each pair folder holds the `candidates.json`, index parts and reply files that `build_shortlist.py` reads." chk=n,n,n,n family=work-folder-trace fix=save the work folder name in the attempt first=A1 origin=new: no record points to the folder that holds its replies.
F1.1 resolved
