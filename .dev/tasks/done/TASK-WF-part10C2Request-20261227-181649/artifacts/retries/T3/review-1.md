a8922b865883399e9a13fd4fc310e3e2140c2c5d tree=f2c9e21b2a96731451c66ecd87c5909c38f85ca7
T3.AC1 met ftd/rows.py:202, tests/test_rows_review.py:149
T3.AC2 met ftd/rows.py:191, tests/test_rows_review.py:169
T3.AC3 met ftd/rows.py:190, tests/test_rows_review.py:164
T3.AC4 met ftd/rows.py:210, tests/test_rows_review.py:153
T3.AC5 met ftd/rows.py:209, tests/test_rows_review.py:181
T3.AC6 met ftd/calls.py:268, tests/test_rows_review.py:188
T3.AC7 met ftd/rows.py:83, tests/test_rows_review.py:197
T3.AC8 met ftd/rows.py:214, tests/test_rows_review.py:244
T3.AC9 met ftd/rows.py:194, tests/test_rows_review.py:208
T3.AC10 met tests/test_rows_review.py:213
T3.AC11 unmet T3.AC11@./artifacts/t3-green.md:3 F1.1
F1.1 sev=blocking trigger=B1 ac=T3.AC11 at=.dev/tasks/to-do/TASK-WF-part10C2Request-20261227-181649/artifacts/t3-green.md:3 anchor="`./artifacts/t3-red.md` and `./artifacts/t3-green.md` hold the failing and passing runs." chk=y,n,n,n family=evidence-file fix=put the passing run in t3-green.md first=A1 origin=new: t3-green.md holds a failed run
F1.2 sev=blocking trigger=B4 ac=scope at=.dev/eval-workspaces/exp-find-then-disprove/tests/test_rows_review.py:125 anchor="Extend `F/tests/test_rows.py`." chk=n,n,n,y family=test-location fix=move the new tests to tests/test_rows.py first=A1 origin=new: the arm B tests are in another file
F1.3 sev=note trigger=none ac=scope at=.dev/eval-workspaces/exp-find-then-disprove/ftd/rows.py:183 anchor=.dev/eval-workspaces/exp-find-then-disprove/ftd/arm_a_prompt.py:49 chk=n,n,n,n family=criteria-slice fix=cut at the whole line first=A1 origin=new: the criteria are cut at the first place the label words appear in the brief
