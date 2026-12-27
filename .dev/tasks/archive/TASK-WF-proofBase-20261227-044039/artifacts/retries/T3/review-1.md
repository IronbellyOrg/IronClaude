a4953a948db31cd28b5d04982f83eb11e5483f94 tree=none
T3.AC1 met common.py:25
T3.AC2 met common.py:35
T3.AC3 met common.py:32
F1.1 sev=blocking trigger=B3 ac=scope at=.dev/eval-workspaces/exp-proof-checks/tests/test_common_box.py:21 anchor=.dev/eval-workspaces/exp-proof-checks/tests/test_common_box.py:21 chk=n,n,y,y family=git-env fix=remove every GIT_ variable from the env of each git call covers="Every test runs in a temporary folder and leaves the repository unchanged." first=A1 origin=unknown: with an inherited GIT_DIR the test commits into the real repository
F1.2 sev=minor trigger=none ac=T3.AC3 at=.dev/eval-workspaces/exp-proof-checks/tests/test_common_box.py:43 anchor=.dev/eval-workspaces/exp-proof-checks/common.py:32 chk=n,n,n,n family=weak-refusal-test fix=match the refusal text first=A1 origin=unknown: dash cases would pass without the refusal
