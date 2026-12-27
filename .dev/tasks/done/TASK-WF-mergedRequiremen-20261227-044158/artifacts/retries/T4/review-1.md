a4953a948db31cd28b5d04982f83eb11e5483f94 tree=none
T4.AC1 unmet (F1.1) .dev/eval-workspaces/exp-readiness-verdict/tests/test_queries.py:115-126
T4.AC2 met .dev/eval-workspaces/exp-readiness-verdict/tests/test_queries.py:129-134
T4.AC3 met .dev/eval-workspaces/exp-readiness-verdict/collect.py:179-205
T4.AC4 met .dev/eval-workspaces/exp-readiness-verdict/collect.py:137-161
T4.AC5 unmet (F1.2) .dev/eval-workspaces/exp-readiness-verdict/collect.py:256-263
T4.AC6 met .dev/eval-workspaces/exp-readiness-verdict/collect.py:235-249
F1.1 sev=blocking trigger=B1 ac=T4.AC1 at=.dev/eval-workspaces/exp-readiness-verdict/tests/test_queries.py:115 anchor="a test reads each one back from a made-up reply" chk=y,n,n,n family=readback-coverage fix=add issue comment and ready event, assert every value first=start origin=unknown: most fields are never read back.
F1.2 sev=blocking trigger=B1 ac=T4.AC5 at=.dev/eval-workspaces/exp-readiness-verdict/collect.py:260 anchor="A run prints the number of pull requests found and saved, and exits non-zero when one could not be read." chk=y,n,n,n family=timeout-unhandled fix=turn TimeoutExpired into ReadFailed first=start origin=unknown: a timeout ends the run with a traceback.
F1.3 sev=blocking trigger=B4 ac=scope at=.dev/tasks/to-do/TASK-WF-mergedRequiremen-20261227-044158/artifacts/t4-test.md:1 anchor="Each new check is first shown failing." chk=n,n,n,y family=red-evidence fix=save a failing run against the code before this task first=start origin=unknown: no failing run is recorded.
