79f678aa39ed4965ad5ce6349b6da43a04c92860
family: failed-start-overbroad (a sentence that gives the failed ending to every run that cannot build its transport or has an empty model list, without excluding resume and the launching process of a background run)
family: terminal-without-outputs (a sentence that says every run writes the worker outputs and merged.md before the final state)
probe: search the four documents this task touched for "cannot build its transport", "empty model list" and "writes the per-worker outputs"
sites in the reviewed tree r1-1: docs/swarm/command-reference.md lines 26, 70, 279 and 280
after the fix: the three sentences say "a new run" or "A run that reaches its workers" and name the resume and the launching process of a background run as exceptions; review r2-1 marks F1.1, F1.2 and F1.3 resolved
