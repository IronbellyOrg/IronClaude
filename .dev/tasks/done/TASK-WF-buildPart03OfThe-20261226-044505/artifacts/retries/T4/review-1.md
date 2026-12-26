5a1711e34c20d6fe2e40e5648e1bd250a2ad1aa7 tree=9d204e996576c177727285509a7360ca09b1eafa review=r1-1
T4.AC1 met: .dev/eval-workspaces/exp-subtract-first/tests/test_score.py:409-417, .dev/eval-workspaces/exp-subtract-first/score.py:333-339
T4.AC2 met: .dev/eval-workspaces/exp-subtract-first/tests/test_score.py:420-424, .dev/eval-workspaces/exp-subtract-first/score.py:368-370
T4.AC3 met: .dev/eval-workspaces/exp-subtract-first/tests/test_score.py:427-437, .dev/eval-workspaces/exp-subtract-first/score.py:342-345
T4.AC4 met: .dev/eval-workspaces/exp-subtract-first/tests/test_score.py:440-453, .dev/eval-workspaces/exp-subtract-first/score.py:259-273
T4.AC5 met: .dev/eval-workspaces/exp-subtract-first/tests/test_score.py:456-467, .dev/eval-workspaces/exp-subtract-first/score.py:340-354
T4.AC6 met: .dev/eval-workspaces/exp-subtract-first/tests/test_score.py:470-476, .dev/eval-workspaces/exp-subtract-first/score.py:334-335
T4.AC7 met: .dev/eval-workspaces/exp-subtract-first/tests/test_score.py:479-483, .dev/eval-workspaces/exp-subtract-first/score.py:301-304
T4.AC8 met: .dev/eval-workspaces/exp-subtract-first/tests/test_score.py:486-487, .dev/eval-workspaces/exp-subtract-first/score.py:319
T4.AC9 met: .dev/eval-workspaces/exp-subtract-first/tests/test_score.py:490-502, .dev/eval-workspaces/exp-subtract-first/score.py:349-350
T4.AC10 met: .dev/eval-workspaces/exp-subtract-first/tests/test_score.py:508-521, .dev/eval-workspaces/exp-subtract-first/score.py:278-280
T4.AC11 met: .dev/eval-workspaces/exp-subtract-first/tests/test_score.py:524-532, .dev/eval-workspaces/exp-subtract-first/score.py:364-367
T4.AC12 met: .dev/eval-workspaces/exp-subtract-first/tests/test_score.py:535-540, .dev/eval-workspaces/exp-subtract-first/score.py:326-332
T4.AC13 met: ./artifacts/t4-green.md:8, ./artifacts/t4-red.md:172
F1.1 sev=blocking trigger=B2 ac=scope at=.dev/eval-workspaces/exp-subtract-first/score.py:248 anchor=.dev/eval-workspaces/exp-subtract-first/score.py:28 ; "for every input that `pairs` accepts, also an empty list, it returns a text" chk=n,y,n,y family=non-finite-seconds fix=refuse non-finite floats in number(), or print them in show() without int(), and add a test with seconds of infinity covers="It raises only what `pairs` raises" first=A1 origin=new: a line with `seconds` = float("inf") (json.loads reads `Infinity`) passes `pairs`, then show() calls int(inf) and report() raises OverflowError, against the docstring at score.py:293.
F1.2 sev=blocking trigger=B4 ac=scope at=.dev/eval-workspaces/exp-subtract-first/score.py:338 anchor="every complete pair as one row of a second table: case, repeat, whether it is both-accepted, whether it is a win, and its cut" chk=n,n,n,y family=pair-row-cut fix=print the cut for every complete pair and assert it on a pair that is not both-accepted first=A1 origin=new: such a row shows "-" instead of its cut.
F1.3 sev=blocking trigger=B2 ac=scope at=.dev/eval-workspaces/exp-subtract-first/score.py:239 anchor=.dev/eval-workspaces/exp-subtract-first/score.py:142 chk=n,y,n,n family=pair-row-win-label fix=head the column "win" first=A1 origin=new: it is headed "B smaller" but prints "no" for a pair that is not both-accepted even when B added fewer lines (A adds 10 and is not accepted, B adds 1 and is accepted).
F1.4 sev=blocking trigger=B4 ac=scope at=.dev/eval-workspaces/exp-subtract-first/score.py:355 anchor="Decimals in the text are rounded for reading (cuts as a fraction and a percentage)" chk=n,n,n,y family=cut-format fix=print cuts as fraction and percentage in the spread row and in the line-cut pass line first=A1 origin=new: the spread row prints a bare decimal (0.5) and the pass line prints "median cut 1/2" with no percentage (score.py:183).
F1.5 sev=minor trigger=none ac=scope at=.dev/eval-workspaces/exp-subtract-first/score.py:248 anchor=none chk=n,n,n,n family=large-number-format fix=use a fixed-point format for non-whole values first=A1 origin=new: from 10,000 up they print in exponent form (123456.5 as 1.235e+05), which token figures will reach.
F1.6 sev=minor trigger=none ac=T4.AC4 at=.dev/eval-workspaces/exp-subtract-first/tests/test_score.py:445 anchor=none chk=n,n,n,n family=rulings-absent-test fix=assert that a side B line with no `rulings` key prints "not recorded" first=A1 origin=new: the behaviour is right (score.py:262, score.py:271-272) but no test holds it.
F1.7 sev=minor trigger=none ac=T4.AC10 at=.dev/eval-workspaces/exp-subtract-first/tests/test_score.py:511 anchor=none chk=n,n,n,n family=spread-row-assertions fix=assert all seven spread rows first=A1 origin=new: the test checks two when no pair is both-accepted and one when exactly one pair is; the code (score.py:276-282) is right for all.
F1.8 sev=note trigger=none ac=scope at=.dev/eval-workspaces/exp-subtract-first/score.py:189 anchor=none chk=n,n,n,n family=pass-rule-edit fix=none needed, record it first=A1 origin=new: Task 4 changed Task 2's pass_rule. With no open pair the verdict is the same as before for every input, and only the `why` sentence differs.
parent note: status lines of the passing review r3-1 (attempt 3, tree 17a3a524edf687acae98e51f5fede8db70070546), appended before the complete line.
F1.1 resolved
F1.2 resolved
F1.3 resolved
F1.4 resolved
