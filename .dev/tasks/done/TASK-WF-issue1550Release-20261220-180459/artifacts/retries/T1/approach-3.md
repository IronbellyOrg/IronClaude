Implementer claims (attempt 3, brief ./artifacts/retries/T1_brief-3.md, not verified by review):
1. Step 1: restored common.sh and docs/testing/release/a6-baseline.md from the attempt 2 checkpoint tree 03d7797d0d6ed1662c42915d0ec6a2b470d68e67, so both files are as attempt 2 left them.
2. Step 2: added one row to the SKILL.md error table directly after the `REFUSE bad_catalogue` row: `REFUSE mode_conflict` with both causes and their ways out in the wording of plan line 94, Stops? `Yes`.
3. Step 3: nothing else in SKILL.md changed.
4. Step 4: make sync-dev and make verify-sync ran ("All components in sync"); no .claude/ path is staged.
5. Task 4 note: the Task 4 `mode_conflict` error-table row is already in place, so the Task 4 implementer only checks it and does not add a second `mode_conflict` row (coordinator ruling msg_8610062eeaf8 under Clay's standing direction: "Task 4 then skips that row").
6. The row's first cause (the mode mismatch refusal of `open`) becomes true when Task 2 lands; the same kind of forward reference as the note F2.1.
