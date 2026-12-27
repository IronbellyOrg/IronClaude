a4953a948db31cd28b5d04982f83eb11e5483f94 tree=none
T3.AC1 unmet (F1.1) .dev/eval-workspaces/exp-readiness-verdict/collect.py:33
T3.AC2 met .dev/eval-workspaces/exp-readiness-verdict/collect.py:49
T3.AC3 met .dev/eval-workspaces/exp-readiness-verdict/tests/test_collect.py:94
T3.AC4 met .dev/eval-workspaces/exp-readiness-verdict/collect.py:45
F1.1 sev=blocking trigger=B1 ac=T3.AC1 at=.dev/eval-workspaces/exp-readiness-verdict/collect.py:33 anchor="A GraphQL mutation, a REST method other than GET, and a request with a body field that would turn a REST call into a write are each refused before the runner is called." chk=y,n,n,n family=read-guard-bypass fix=refuse comments, refuse operationName and other unknown field keys, search the raw text first=start origin=unknown: a mutation hidden after a # in a string, or after a carriage return, passes the guard.
