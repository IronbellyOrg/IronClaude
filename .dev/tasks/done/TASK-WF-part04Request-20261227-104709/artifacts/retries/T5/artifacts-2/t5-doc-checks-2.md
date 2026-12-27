argv: env PYTHONDONTWRITEBYTECODE=1 uv run python /tmp/ic1671/impl6/doc_checks.py
exit code: 0
result: pass
complete: yes
summary: kind=command kept=55 of=55 truncated=no
raw: .dev/evidence/TASK-WF-part04Request-20261227-104709/t5-doc-checks-2-20261227T111836Z-df53a79e.log sha256=df53a79eb245e08de8611d5582512928468a90b181929a1b0736887f44413b8a bytes=2317 lines=55 redactions=0
@@ raw 1-55 sha256=df53a79eb245e08de8611d5582512928468a90b181929a1b0736887f44413b8a
ok   D1 arm B kept blocks at any grade
ok   D1 B-today needs grade blocking
ok   D2 one answer covers two repeats
ok   D2 two answers stop
ok   D3 left-out case counts in E
ok   D4 every call added, invalid tokens not
ok   D5 a call served by another model gives no stand-in
ok   D5 unknown counter in time stops in a counted case
ok   D6 unscored row ignored
ok   D6 missing row gives no verdict
ok   D7 b_today blocked is not compared
ok   D7 nothing compared in a failed row
ok   D8 the rule is data
ok   D9 a passing study has no reason
ok   D10 left-out defective case changes no token sum
ok   limit: failed arm B row, unprotected finding, no label needed
ok   limit: no label for a B-today only finding
ok   limit: only the after-last-call moment is asked for
ok   D1 arm A blocks by grade
ok   D1 arm B protected blocks only when graded blocking
ok   D1 B-today drops disproved
ok   D2 one answer across arms
ok   D2 the dismissed question is answered by the catch label
ok   D2 one clean-block answer across arms
ok   D2 a failed clean row needs a label
ok   D2 a yes makes the case defective
ok   D2 a label naming no finding stops
ok   D2 two claims under one id with no label on it do not stop
ok   D2 a label on that id stops
ok   D3 a dismissed finding answered yes gives E 1
ok   D3 a dismissed finding answered no gives E 0
ok   D4 invalid attempt tokens are not added
ok   D5 a missing stand-in fails line 3 only where counted
ok   D5 nothing of a left-out case is counted
ok   D6 a doubled row stops
ok   D6 a row of no scored case stops
ok   D6 a row of another study stops
ok   D6 a row of another root hash stops
ok   D6 a label of another study stops
ok   D6 a check record of another study stops
ok   D7 a wrong place_match stops
ok   D7 a wrong blocked stops
ok   D7 a wrong outcome stops
ok   D7 a wrong b_today place_match stops
ok   D7 an unprotected arm B finding without an outcome stops
ok   D9 words
ok   D9 lines are listed
ok   D9 integrity alone, no row read
ok   D9 the first failing computation is named
ok   D10 R3 removes only what was added
ok   D10 a left-out case adds none under R2
ok   limit: an unproven security finding needs its dismissed label
ok   limit: a missing stand-in gives incomplete
ok   limit: every missing row is named
ok   limit: one missing label is named
