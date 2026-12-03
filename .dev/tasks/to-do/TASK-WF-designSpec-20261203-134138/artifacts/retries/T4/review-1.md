ca2d47409cfd788b698cb9231ae7e4ef4bc5cfb8 tree=b76fbbb3b1a41d1634358943878b803b20a8513a
T4.AC1 unmet (F1.1) T4.AC1@.dev/tasks/to-do/TASK-WF-designSpec-20261203-134138/artifacts/scale-grid-inventory.md:27
T4.AC2 met T4.AC2@tests/observe/test_render.py:102
T4.AC3 met T4.AC3@.dev/tasks/to-do/TASK-WF-designSpec-20261203-134138/artifacts/scale-grid-inventory.md:3
F1.1 sev=blocking trigger=B1 ac=T4.AC1 at=.dev/tasks/to-do/TASK-WF-designSpec-20261203-134138/artifacts/scale-grid-inventory.md:27 anchor=src/superclaude/cli/observe/fixtures/uneven.json (80 rows over run-a 60, run-b to run-e 5 each) chk=y,y,n,n family=case-cell-claim fix=measure the variants and mark covered the case-cell pairs a variant matches first=A1 origin=new: blanket "missing" for every case at every size cell is false for uneven at (80,5); variant sizes were not measured.
F1.2 sev=note trigger=none ac=T4.AC1 at=.dev/tasks/to-do/TASK-WF-designSpec-20261203-134138/artifacts/scale-grid-inventory.md:34 anchor=fixtures/golden-stale.json chk=n,n,n,n family=case-cell-claim fix=cite tests/observe/test_golden_contract.py for golden-stale first=A1 origin=new: stale-source row omits the golden-stale test.
