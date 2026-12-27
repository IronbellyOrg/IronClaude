cac3654997245eaa8a43ad24d7d2bc59a9d7ac34 tree=36fda0c7c43993a4d9f1f4289e503ca07223eb42
F1.1 resolved
F1.2 resolved
T1.AC1 met ftd/calls.py:57, tests/test_calls.py:42
T1.AC2 met ftd/calls.py:57, tests/test_calls.py:52
T1.AC3 met ftd/calls.py:35, tests/test_calls.py:62
T1.AC4 met ftd/calls.py:70, tests/test_calls.py:70
T1.AC5 met ftd/calls.py:28, tests/test_calls.py:83
T1.AC6 unmet (F2.1) ftd/calls.py:54, ftd/calls.py:79, ftd/formats.py:37
T1.AC7 met T1.AC7@./artifacts/t1-red.md:2, T1.AC7@./artifacts/t1-green-2.md:2
F2.1 sev=blocking trigger=B1 ac=T1.AC6 at=.dev/eval-workspaces/exp-find-then-disprove/ftd/calls.py:54 anchor="Each returned entry passes the `_CALL` check inside a repeat row written with `formats.write_records`." chk=y,n,n,n family=blank-text-in-entry fix=store a blank reply identifier as null and a blank served name as null, with one test for both covers="Each returned entry passes the `_CALL` check" first=A1 origin=late: an empty or all-space message id, or a served line with no name, is returned as an empty text and the row check rejects it
F2.2 sev=note trigger=none ac=scope at=.dev/eval-workspaces/exp-find-then-disprove/ftd/calls.py:36 anchor=.dev/eval-workspaces/exp-find-then-disprove/ftd/formats.py:365 chk=n,n,n,n family=line-splitting fix=split the stream on newline only first=A1 origin=late: splitlines also splits on rare characters, which could drop an event
