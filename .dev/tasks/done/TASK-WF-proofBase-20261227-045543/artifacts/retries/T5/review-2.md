a4953a948db31cd28b5d04982f83eb11e5483f94 tree=none
F1.1 resolved
F1.2 resolved
F1.3 resolved
F2.1 resolved
T5.AC1 unmet (F2.5) testdiff.py:22; T5.AC2 met testdiff.py:61; T5.AC3 met testdiff.py:45; T5.AC4 met testdiff.py:15
F2.5 sev=blocking trigger=B1 ac=T5.AC1 at=.dev/eval-workspaces/exp-proof-checks/testdiff.py:22 anchor="An edited test, an added test and a test whose only change is a decorator are each returned with the earlier node (or none) and the later node" chk=y,n,n,n family=duplicate-name fix=among definitions with the same class path and name, first pair those whose syntax trees are identical, then pair the rest in order, and add one test that inserts a same-named test above an existing one covers="an added test" first=A2 origin=unknown: Same-named tests are matched only by their order, so a new one added above an existing one is returned with the old test as its earlier version, and the untouched old test is returned as newly added.
