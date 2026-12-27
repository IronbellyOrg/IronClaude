f9c53ec66b14d88c00dec91d41271dbced8f6966 tree=876f97ae8074fc3998b3e125b1424740160c3b27
T1.AC1 met ftd/rows.py:13, tests/test_rows.py:23
T1.AC2 met ftd/reply.py:205, tests/test_rows.py:36
T1.AC3 met ftd/rows.py:16, tests/test_rows.py:47
T1.AC4 met ftd/rows.py:46, tests/test_rows.py:54
T1.AC5 met ftd/rows.py:44, tests/test_rows.py:62
T1.AC6 met ftd/rows.py:54, tests/test_rows.py:73
T1.AC7 met ftd/rows.py:59, tests/test_rows.py:97
T1.AC8 met ftd/rows.py:64, tests/test_rows.py:104
T1.AC9 met T1.AC9@./artifacts/t1-red.md:18, T1.AC9@./artifacts/t1-green.md:8
F1.1 sev=blocking trigger=B2 ac=scope at=.dev/eval-workspaces/exp-find-then-disprove/ftd/rows.py:13 anchor="then `y`, `n`, `yes` or `no` as a whole word" chk=n,n,n,y family=safety-tag-pattern fix=end the value only where no letter or digit follows, also over an underscore covers="as a whole word" first=A1 origin=new: safety: no_timeout is set becomes timeout is set
F1.2 sev=blocking trigger=B2 ac=scope at=.dev/eval-workspaces/exp-find-then-disprove/ftd/rows.py:13 anchor="with optional spaces and bold or code marks" chk=n,n,n,y family=safety-tag-pattern fix=allow spaces and marks in any order around the separator covers="optional spaces and bold or code marks" first=A1 origin=new: safety **=** y is not removed
F1.3 sev=note trigger=none ac=scope at=.dev/eval-workspaces/exp-find-then-disprove/ftd/rows.py:34 anchor="claim_sha256" chk=n,n,n,n family=claim-whitespace fix=leave it first=A1 origin=new: runs of spaces are collapsed also where no tag was
