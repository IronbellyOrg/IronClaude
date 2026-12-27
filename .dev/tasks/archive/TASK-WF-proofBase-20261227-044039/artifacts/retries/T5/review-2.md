a4953a948db31cd28b5d04982f83eb11e5483f94 tree=none
F1.1 resolved
F1.2 resolved
F1.3 resolved
T5.AC1 unmet (F1.5) testdiff.py:17; T5.AC2 met testdiff.py:12; T5.AC3 met testdiff.py:21; T5.AC4 met testdiff.py:10
F1.5 sev=blocking trigger=B1 ac=T5.AC1 at=.dev/eval-workspaces/exp-proof-checks/testdiff.py:25 anchor="An edited test, an added test and a test whose only change is a decorator are each returned" chk=y,n,n,n family=conditional-test-definitions fix=also walk the bodies of `if`, `try` and `with` blocks for tests and classes, keeping their conditions and other statements as helpers covers="each returned with the earlier node (or none) and the later node; `helper_changed` is false when only tests change" first=A2 origin=unknown: A test defined inside an `if`, `try` or `with` block, for example under `if sys.platform != "win32":`, is never found. The code records the whole block as a helper, so editing or adding that test returns no test and sets `helper_changed` to true. pytest still collects such tests.
Note: the reviewer numbered this F1.5 because the prompt asked for that. F1.4 (line limit, review-1.md) is still open: the folder holds 556 lines against the plan's 500.
