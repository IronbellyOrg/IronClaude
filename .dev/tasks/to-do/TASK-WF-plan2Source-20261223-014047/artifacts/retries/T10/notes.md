369b4d41eb0d4ba5e31db55d6a1b94b3711e5b71
A1 r1-1 F1.1 minor src/superclaude/cli/review/decide/eval/canary.py:81 ac=T10.AC1 n,n,n,n `check` reports clean for any non-empty file without the marker, so a session that failed before trying anything passes. Task 11 must also show that the session finished.
A1 r1-1 F1.2 minor src/superclaude/cli/review/decide/eval/canary.py:34 ac=T10.AC2 n,n,n,n A private folder before the freeze, or a separate case folder, has no `study.key`, so `plant` accepts it.
A1 r1-1 F1.3 minor src/superclaude/cli/review/decide/eval/canary.py:21 ac=scope n,n,n,n `plant` and `marker` open a `keys/` folder and are not listed in `cases.KEY_OPENERS`.
