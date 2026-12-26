5a1711e34c20d6fe2e40e5648e1bd250a2ad1aa7 tree=9b9ff09bfe8b667dacd29199b6a7e3417337b5d0 review=r2-2
F2.1 resolved
T4.AC1 met: .dev/eval-workspaces/exp-subtract-first/tests/test_score.py:409-419; .dev/eval-workspaces/exp-subtract-first/score.py:342, .dev/eval-workspaces/exp-subtract-first/score.py:346-347, .dev/eval-workspaces/exp-subtract-first/score.py:377-379
T4.AC2 met: .dev/eval-workspaces/exp-subtract-first/tests/test_score.py:445-449; .dev/eval-workspaces/exp-subtract-first/score.py:377-379
T4.AC3 met: .dev/eval-workspaces/exp-subtract-first/tests/test_score.py:452-462; .dev/eval-workspaces/exp-subtract-first/score.py:350-353, .dev/eval-workspaces/exp-subtract-first/score.py:377-378
T4.AC4 met: .dev/eval-workspaces/exp-subtract-first/tests/test_score.py:465-478; .dev/eval-workspaces/exp-subtract-first/score.py:268-282
T4.AC5 met: .dev/eval-workspaces/exp-subtract-first/tests/test_score.py:481-493; .dev/eval-workspaces/exp-subtract-first/score.py:348-362
T4.AC6 met: .dev/eval-workspaces/exp-subtract-first/tests/test_score.py:496-502; .dev/eval-workspaces/exp-subtract-first/score.py:343-344
T4.AC7 met: .dev/eval-workspaces/exp-subtract-first/tests/test_score.py:505-510; .dev/eval-workspaces/exp-subtract-first/score.py:285-291, .dev/eval-workspaces/exp-subtract-first/score.py:310-313
T4.AC8 met: .dev/eval-workspaces/exp-subtract-first/tests/test_score.py:513-514; .dev/eval-workspaces/exp-subtract-first/score.py:328, .dev/eval-workspaces/exp-subtract-first/score.py:368
T4.AC9 met: .dev/eval-workspaces/exp-subtract-first/tests/test_score.py:517-529; .dev/eval-workspaces/exp-subtract-first/score.py:305, .dev/eval-workspaces/exp-subtract-first/score.py:357-358, .dev/eval-workspaces/exp-subtract-first/score.py:366-367
T4.AC10 met: .dev/eval-workspaces/exp-subtract-first/tests/test_score.py:532-548; .dev/eval-workspaces/exp-subtract-first/score.py:287-289, .dev/eval-workspaces/exp-subtract-first/score.py:328-330, .dev/eval-workspaces/exp-subtract-first/score.py:369, .dev/eval-workspaces/exp-subtract-first/score.py:371
T4.AC11 met: .dev/eval-workspaces/exp-subtract-first/tests/test_score.py:551-559; .dev/eval-workspaces/exp-subtract-first/score.py:373-376
T4.AC12 met: .dev/eval-workspaces/exp-subtract-first/tests/test_score.py:562-567; .dev/eval-workspaces/exp-subtract-first/score.py:335-341
T4.AC13 met: ./artifacts/t4-red.md:2 (tests failed first); ./artifacts/t4-green.md:2; ./artifacts/t4-green-3.md:2 and the full copy of that run, line 4 (170 passed)
F2.4 sev=blocking trigger=B2 ac=scope at=.dev/eval-workspaces/exp-subtract-first/score.py:316 anchor=.dev/eval-workspaces/exp-subtract-first/score.py:261 chk=n,y,n,y family=oversize-number fix=in seen(), print "not recorded" for a whole number whose size is TOO_LARGE or more, and add one assert to the superseded-lines test covers="for every input that `pairs` accepts, also an empty list, it returns a text" first=A1 origin=late: a superseded (replaced) result line whose case, side, repeat, state or reason is a whole number of more than 4300 digits is skipped by `pairs` (score.py:108-109), then `str()` at score.py:261 raises ValueError inside `report`, so the statement at score.py:302 is false for it. Found by reading, not run. In practice this is essentially unreachable: Python's JSON reader refuses whole numbers that long by default, so only a caller that builds the lines in memory could pass one.
parent note: the reviewer wrote this finding as F3.1; it is numbered F2.4 here because it belongs to the second review of attempt 2 (ids F2.1 to F2.3 were used by review r2-1, whose blocking line F2.1 is kept in repair-2-1.md).
parent note: status lines of the passing review r3-1 (attempt 3, tree 17a3a524edf687acae98e51f5fede8db70070546), appended before the complete line.
F2.1 resolved
F2.4 resolved
