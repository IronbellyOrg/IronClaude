71d43398d823f4d2a5a16bb8232811c1dee2631c
A1 r1-1 F1.1 note src/superclaude/cli/coord_watch/observation.py:392-404 ac=T3.AC1 n,n,n,n the code never forces result to None for a waived row; the plan's "result unknown" holds because an unreadable contract already yields a result of None, and no test pins a waived row that carries a non-None result.
