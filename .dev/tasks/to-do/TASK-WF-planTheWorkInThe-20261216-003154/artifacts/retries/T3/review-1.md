87cb20ce025b5fd3a7be303f1ede7a037174afd4 tree=a2cd5c89c3ed2842553eed996340ab9ee2f90fb2
T3.AC1 unmet (F1.1): artifacts/t3-assignee-test.log:1 holds only the output [] and not the jq test it came from
T3.AC2 met; T3.AC3 met
F1.1 sev=blocking trigger=B1 ac=T3.AC1 at=.dev/tasks/to-do/TASK-WF-planTheWorkInThe-20261216-003154/artifacts/t3-assignee-test.log:1 anchor=the test and its output are saved in ./artifacts/t3-assignee-test.log chk=y,n,n,n family=t3-test-log fix=write the jq test command plus its output into t3-assignee-test.log first=start origin=new: the log holds only the output [] so the jq test it came from is absent.
