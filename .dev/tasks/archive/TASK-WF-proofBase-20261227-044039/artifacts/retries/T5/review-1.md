a4953a948db31cd28b5d04982f83eb11e5483f94 tree=none
T5.AC1 unmet (F1.1, F1.2); T5.AC2 met testdiff.py:38; T5.AC3 unmet (F1.3); T5.AC4 met testdiff.py:10
F1.1 sev=blocking trigger=B1 ac=T5.AC1 at=.dev/eval-workspaces/exp-proof-checks/testdiff.py:22 anchor="helper_changed is false when only tests change" chk=y,n,n,n family=new-test-class fix=a whole added class is judged by its members first=A1 origin=unknown
F1.2 sev=blocking trigger=B1 ac=T5.AC1 at=.dev/eval-workspaces/exp-proof-checks/testdiff.py:20 anchor="each returned" chk=y,n,n,n family=methods-outside-test-classes fix=open every class first=A1 origin=unknown
F1.3 sev=blocking trigger=B1 ac=T5.AC3 at=.dev/eval-workspaces/exp-proof-checks/testdiff.py:40 anchor="module constant" chk=y,n,n,n family=sorted-helpers fix=compare without sorting first=A1 origin=unknown
F1.4 sev=blocking trigger=B4 ac=scope at=.dev/eval-workspaces/exp-proof-checks/tests/test_testdiff.py:56 anchor="Under 500 changed lines in total, tests included." chk=n,n,n,y family=line-limit fix=cut at least 53 lines across the folder, or get the owner's approval to raise the limit first=A1 origin=unknown
Correction: the F1.4 line was left out when this file was first written. It was added before review-2.md, and F1.4 was not put to the re-reviewer.
