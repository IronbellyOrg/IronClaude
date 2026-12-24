78f22fd1e98ca71ee5c4585185da3d2fb90eabde b75522d7b469bfa11572908dd2b9f6b84a26b7fa

F4.1 resolved
F4.2 resolved

**Acceptance criteria**
- T4.AC1 (the listed test cases exist): met. `T4.AC1@tests/sweep/test_turn_end.py:73`. That file passes (36 tests).
- T4.AC2 (the new field has a default, so existing users keep working): met. `T4.AC2@src/superclaude/cli/sweep/models.py:320`
- T4.AC3 (the launch-folder code is unchanged): met. `T4.AC3@src/superclaude/cli/sweep/probes.py:1066`

F4.3 sev=blocking trigger=B4 ac=scope at=src/superclaude/cli/sweep/probes.py:1216 anchor="A worker that waits for its own background jobs or helpers is never shown as waiting because its turn ended. When the log cannot show that nothing is pending, today's 45 minute rule applies." chk=n,n,n,y family=helper-started-job fix=when the turn otherwise qualifies, also read the session's helper logs (within the time budget) for background shell and monitor starts, and leave the value empty while any has no end notice; add a test covers="A worker that waits for its own background jobs or helpers is never shown as waiting" first=A2 origin=fix-induced: A background shell command or monitor started by a helper has no start record in the main log, but it still reports back to the main session. The new code marks the turn as ended while such a job has not yet reported.

Evidence for F4.3 (reviewer's counts from real session logs): 27 cases where a helper's job reported to the main session after a turn that had looked finished; the new _turn_end, run on each log as it stood just before the report, held back 15 and wrongly returned "ended" for 12.
