d6083e3c4567a4d4b1ec0173fd6a31b1b169c2fc
A1 r1-1 F1.1 note src/superclaude/cli/asks/decision_view.py:503 ac=T18.AC1 n,n,n,n LastShown.write is public and unguarded; only LastShown.store enforces the damaged-source rule, so the Task 19 command must call store (or failure_reason) and never write directly
A1 r1-1 F1.2 note src/superclaude/cli/asks/decision_view.py:355 ac=T18.AC1 n,n,n,n a source status newer_version is added beside the four named in requirements 10.2, and the .invalid-<time> rename duplicates the naming rule of store._set_aside_damaged in about 8 lines
