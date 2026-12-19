2f8a362f7075bad2162b5e4d8700bc50d10e64d9
A1 r1-1 F1.1 minor tests/skills/test_iteration_clickup_protocol.py:1020-1028 ac=T29.AC1 n,n,n,n the guard-word check (441-445) cannot be shown to fail on its own; the agent check raises the same message; add a negative with iterplan-worker-guard in the DEFAULTS block of lib/config.py.
A1 r1-1 F1.2 note tests/skills/test_iteration_clickup_protocol.py:290-302 ac=scope n,n,n,n line 297 repeats the stray-marker assert at 296; the "a script fills it" test accepts any quoted occurrence of the name.
A1 r1-1 F1.3 note tests/skills/test_iteration_clickup_protocol.py:390-398 ac=scope n,n,n,n the owner-file read check matches only the bare words read, open, cat and view.
A1 r1-1 F1.4 note tests/skills/test_iteration_clickup_protocol.py:686-701 ac=T29.AC1 n,n,n,n both data negatives trip the count assert first; set equality of the data side is never shown to fail on its own.
A1 r1-1 F1.5 note tests/skills/test_iteration_clickup_protocol.py:305-322 ac=scope n,n,n,n DESIGN 16 also lists no unfilled {{NAME}} in a class B rendering, and R13 and R18 name the protocol test; out of the Task 29 text.
