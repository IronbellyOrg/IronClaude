Earlier blocking findings

F1.1 resolved
F1.2 resolved
F1.3 resolved
F1.4 resolved

Acceptance criteria

T4.AC1 met: .dev/eval-workspaces/exp-find-then-disprove/tests/test_casecheck_list.py:135-137 (the small set, and the full set with `full=True`, both return an empty list).

T4.AC2 met: .dev/eval-workspaces/exp-find-then-disprove/tests/test_casecheck_list.py:89-132 (every listed change has a row, and each row compares the whole set of returned codes).

T4.AC3 met: .dev/eval-workspaces/exp-find-then-disprove/tests/test_casecheck_list.py:182-218. With the scan of the decoded line removed from a copy of the checker held in memory, the second-line key row now fails, so F1.1 is fixed.

T4.AC4 met: .dev/eval-workspaces/exp-find-then-disprove/tests/test_casecheck_list.py:140-144

T4.AC5 met: .dev/eval-workspaces/exp-find-then-disprove/tests/test_casecheck_list.py:147-151

T4.AC6 met: .dev/eval-workspaces/exp-find-then-disprove/tests/test_casecheck_list.py:221-230

T4.AC7 met: .dev/eval-workspaces/exp-find-then-disprove/tests/test_casecheck_list.py:233-237

T4.AC8 met: .dev/eval-workspaces/exp-find-then-disprove/tests/test_casecheck_list.py:263-279

T4.AC9 met: .dev/eval-workspaces/exp-find-then-disprove/tests/test_casecheck_list.py:282-305

T4.AC10 met: .dev/tasks/to-do/TASK-WF-plan1873BRequest-20261226-004357/artifacts/t4-red.txt:1-18 and .dev/tasks/to-do/TASK-WF-plan1873BRequest-20261226-004357/artifacts/t4-green.txt:1-8. My own run of the folder's tests also gave 277 passed.

Findings

F2.1 ac=scope at=.dev/eval-workspaces/exp-find-then-disprove/tests/test_casecheck_list.py:183 anchor=.dev/eval-workspaces/exp-find-then-disprove/ftd/casecheck.py:270 chk=n,n,n,n family=stored-scan-untested fix=add one secret row with no change and a header carrying an extra private-key field, with the field name built from parts (`{**sample.HEADER, "private_" + "key": "abc"}`), expecting `secret` covers="The stored form stays scanned because one imported pattern matches only it": the checker does scan each line as stored, but no row of the secret or change tables depends on it. With that scan removed from an in-memory copy, all those rows still passed, so a later edit could drop it unnoticed and a quoted private-key field would then get through.
