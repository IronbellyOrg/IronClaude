04f3eaff65ee1377050d20abfe077ee99c5a1ea7 17f19fc802b3d7b2fdc5b2783a5897f50c7cc088

**Marks**

- **T2.AC1: unmet** (F1.2). `src/superclaude/cli/sweep/probes.py:2271-2277`: one kind of skipped call gets no `unscanned` row. The rest of the criterion holds: see `tests/sweep/test_read_order.py:524-548`.
- **T2.AC2: met.** `src/superclaude/cli/sweep/probes.py:321` holds nothing back when the reserve is 0, and the engine module still builds its context the same way (`src/superclaude/cli/sweep/module.py:281`).
- **T2.AC3: met.** The command still goes through `_build_context` (`src/superclaude/cli/sweep/commands.py:708`), and no new launch path was added.

F1.1 sev=blocking trigger=B4 ac=scope at=src/superclaude/cli/sweep/probes.py:2336 anchor="Below it the command also starts no further `worker-list` or `task-list` call for a ledger Run that is not the coordinator Run and has no `live_workers`" chk=n,y,n,y family=reserve-recheck fix=check `held()` again before the second `task-list` call and, if true, add an `unscanned` row with the budget reason first=A1 origin=new: The reserve is checked once, before the ready-only `task-list`. If that first call takes the time left below 25 s, the full `task-list` still starts for a Run that should be skipped.
F1.2 sev=blocking trigger=B1 ac=T2.AC1 at=src/superclaude/cli/sweep/probes.py:2277 anchor="Skipped calls show as `unscanned` with the budget reason (R2:R1)" chk=y,y,n,n family=silent-skip fix=when the reserve stops a later worker page and the Run is not yet tied to the project, add the one unnamed `orca worker-list (ledger Run)` row with the budget reason and set `state.truncated` first=A1 origin=new: A ledger Run whose first worker page holds only workers outside the project: the reserve stops page 2, the skip row goes into a temporary list, and that list is thrown away. The report shows no skip and is not marked cut off.
