78f22fd1e98ca71ee5c4585185da3d2fb90eabde a9d2fe896b0a3374202f8126f9947c6b02e16a64

**Acceptance criteria: all three are met.**

- **T4.AC1 (the listed test cases): met.** `tests/sweep/test_turn_end.py:73` holds the case table. The cut-read, old-turn and time-budget tests are at `tests/sweep/test_turn_end.py:152`.
- **T4.AC2 (existing users of the record keep working): met.** `src/superclaude/cli/sweep/models.py:320`, `src/superclaude/cli/sweep/probes.py:1362`.
- **T4.AC3 (start state, launch path unchanged): met.** `src/superclaude/cli/sweep/probes.py:1079`.

F4.1 sev=blocking trigger=B4 ac=scope at=src/superclaude/cli/sweep/probes.py:1201 anchor="A worker that waits for its own background jobs or helpers is never shown as waiting because its turn ended. When the log cannot show that nothing is pending, today's 45 minute rule applies." chk=n,n,n,y family=helper-started-job fix=leave the value empty when the session's helper-log folder names a helper that the main log neither started nor has an end notice for (file names only) covers="A worker that waits for its own background jobs or helpers is never shown as waiting" first=A1 origin=new: A helper started by another helper has no start record in the main log, but it still reports back to the main session. In real logs the new code marks such a turn as ended while that helper is still running.
F4.2 sev=blocking trigger=B4 ac=scope at=src/superclaude/cli/sweep/probes.py:1176 anchor="A worker that waits for its own background jobs or helpers is never shown as waiting because its turn ended." chk=n,n,n,y family=quoted-expiry-words fix=require text.startswith("<event>[Monitor expired after", len(head)) and add a test case covers="never shown as waiting because its turn ended" first=A1 origin=new: An ordinary monitor event whose output quotes the expiry words ends the still-running monitor.
