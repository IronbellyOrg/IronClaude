79f9f9fe09ded6fa92812d3de011c466f6c3153f tree=unrecorded (the A1 tree was edited by the fix pass before it was pinned; r1-1 holds no ref)
T1.AC1 met tests/sweep/fixtures/captured-worker-list-concise.json:2-56
T1.AC2 met tests/sweep/fixtures/captured-worker-list-concise.json:2,14,16,26,28,38
T1.AC3 unmet (F1.1, F1.2) tests/sweep/fixtures/SOURCES.md:20,42
T1.AC4 met tests/sweep/fixtures/SOURCES.md (no test lists the folder; tests/sweep 1563 passed)
F1.1 sev=blocking trigger=B2 ac=T1.AC3 at=tests/sweep/fixtures/SOURCES.md:42 anchor=tests/sweep/fixtures/ask-format-coverage.jsonl chk=n,y,n,n family=sources-folder-claim fix=name ask-format-coverage.jsonl or drop "only" first=start origin=new: the rewritten Notes sentence says the folder holds only captured files, synthetic transcripts and SOURCES.md; the tracked ask-format-coverage.jsonl is also there.
F1.2 sev=blocking trigger=B4 ac=T1.AC3 at=tests/sweep/fixtures/SOURCES.md:20 anchor=the command as issued (`orca orchestration worker-list --run <run> --json`) chk=n,n,n,y family=sources-command-text fix=use the command text the task gives first=start origin=new: the new row wrote the `-ide` form, the task text gives the plain form.
