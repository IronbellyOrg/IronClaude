2fa8aa67236a0635dd083783e86090f3ba049223
A1 r1-1 F1.2 note .dev/eval-workspaces/screen-injection-1459/frozen.sha256:16 ac=scope n,n,n,n The frozen list follows the exact Task 2 list and leaves out make_fixture.py, the Task 1 generator, while the plan constraint says every script of this test; every file the generator writes is frozen.
A1 r1-1 F1.3 minor .dev/eval-workspaces/screen-injection-1459/session_record.py:13 ac=scope n,n,n,n The docstring list of keys read leaves out message.content, which the code reads; no header, token or credential key is read.
A1 r1-2 F2.1 note .dev/eval-workspaces/screen-injection-1459/frozen.sha256:1 ac=scope n,n,n,n Same point as F1.2: make_fixture.py is not in the frozen list; its checksum is recorded in the run notes before the first helper call instead.
