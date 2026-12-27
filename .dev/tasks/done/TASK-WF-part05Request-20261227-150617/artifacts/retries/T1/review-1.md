1644d22c26b8abe04b57b76f112c634ec3904638 tree=173c1809452705501219ee06397dad18a062a370
T1.AC1 met tests/test_freeze.py:66, ftd/freeze.py:133
T1.AC2 met tests/test_freeze.py:76, tests/test_freeze.py:83
T1.AC3 met tests/test_freeze.py:89, ftd/freeze.py:185
T1.AC4 unmet (F1.1) ftd/freeze.py:72
T1.AC5 met tests/test_freeze.py:120, ftd/freeze.py:178
T1.AC6 met tests/test_freeze.py:127, ftd/freeze.py:176
T1.AC7 met tests/test_freeze.py:142, ftd/freeze.py:56
T1.AC8 unmet (F1.1) ftd/freeze.py:72
T1.AC9 met tests/test_freeze.py:159, ftd/freeze.py:185
T1.AC10 met tests/test_freeze.py:183, ftd/freeze.py:203
T1.AC11 met T1.AC11@./artifacts/t1-red.md:2, T1.AC11@./artifacts/t1-green.md:2
F1.1 sev=blocking trigger=B4 ac=T1.AC8 at=.dev/eval-workspaces/exp-find-then-disprove/ftd/freeze.py:72 anchor="For `from X import y`, `X/y.py` or `X/y/__init__.py` is included when it exists." chk=n,n,n,y family=import-resolution fix=use X/y/__init__.py only when it is a file, otherwise fall back to X/y.py, and add a test with a plain folder beside the module covers="X/y.py or X/y/__init__.py is included when it exists" first=A1 origin=new: a folder y/ without __init__.py beside y.py leaves y.py out of the freeze for `from X import y` and refuses `import X.y`
F1.2 sev=blocking trigger=B2 ac=scope at=.dev/eval-workspaces/exp-find-then-disprove/ftd/freeze.py:5 anchor=.dev/eval-workspaces/exp-find-then-disprove/ftd/freeze.py:133 chk=n,y,n,n family=docstring fix=narrow the sentence first=A1 origin=new: the module description says each function takes both folders; root_hash_of takes neither
F1.3 sev=minor trigger=none ac=T1.AC10 at=.dev/eval-workspaces/exp-find-then-disprove/tests/test_freeze.py:183 anchor="Each kind of verify failure makes a valid `ftd-check/1` record" chk=n,n,n,n family=test-coverage fix=add missing-file, new-file and other-study cases first=A1 origin=new: the record test does not cover a missing file, a new ordinary file or a wrong study
