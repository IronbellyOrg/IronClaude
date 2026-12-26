602e2e30df1837fb4754aa2f1a4e30862ea3e351
A1 r1-1 F1.1 note .dev/eval-workspaces/exp-finding-followups/notes.py:81 ac=scope n,n,n,n the file list is cached per commit name, so a moving name such as HEAD would return a stale list inside one process; nothing in this task rests on it because the pool commit is a fixed id
A1 r1-1 F1.2 note .dev/eval-workspaces/exp-finding-followups/notes.py:84 ac=scope n,n,n,n splitlines() also cuts at form feed, U+0085 and U+2028, so a file name holding one of those would be read as two paths; the same call is at notes.py:122
A1 r1-1 F1.3 note .dev/eval-workspaces/exp-finding-followups/test_notes.py:282 ac=T3.AC8 n,n,n,n the test pins the exact line break and indent of the subprocess.run call, so a reformat of notes.py fails it with no change in behaviour
A1 r1-1 F1.4 note .dev/eval-workspaces/exp-finding-followups/test_notes.py:139 ac=scope n,n,n,n the constant DAY is never used
