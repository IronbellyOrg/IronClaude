12385b22d9edf1817a148c7da96f3248c007964c
reviewed tree: 614aceaa818d9eba0dd6a51baf15d2f135ab1a29 (review r1-1, attempt 1)
T5.AC1: met (refs/create.md:84-90)
T5.AC2: met, with one gap (negative pin not written; refs/create.md:86, :90)
T5.AC3: met (artifacts/t5-pass.log:1)
T5.AC4: met (tests/skills/test_issue_protocol.py:3224)
T5.AC5: met (refs/create.md:80)
F1.1 sev=blocking trigger=B4 ac=scope at=.dev/tasks/to-do/TASK-WF-designSpec-20261222-083206/artifacts/line-count.md:7-8 anchor="If the count stays over 200 after all three drops, record the count and the reason in `./artifacts/line-count.md` and continue" chk=amiss=n,false=n,harm=n,constraint=y family=line-budget fix=apply the second and third drops, or record the final count and the reason in line-count.md first=A1 origin=new: only drop 1 was applied; the shell-split check and the guard.log asserts of the chain test still exist, and no reason for staying over 200 is recorded.
