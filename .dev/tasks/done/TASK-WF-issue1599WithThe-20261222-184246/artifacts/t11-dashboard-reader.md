dashboard reader result: not run

Reason: the live read of one worker-list row needs a call to the installed Orca (`orca orchestration worker-list --json --limit 1`). This session runs under a launch-level guard (started by the issue claim at level full with submit) that blocks every Orca call except the sanctioned worker messages (ask, send, check): the call was refused with "Blocked: starting or messaging another agent or session (claude, ccsession, orca, ...)". No workaround was tried, so no current worker-list row was read and no key list is given.

What was read in the repository (read only, no file changed):
- `src/superclaude/cli/observe/parse.py` lines 58 to 90: the verified-key table `_FIELDS` (the top-level keys, `resource.*` including `resource.worktreeId`, and the `projection.*` keys).
- `src/superclaude/cli/observe/adapter.py` lines 29, 127, 153 and 177: `WORKER_LIST_TEMPLATE`, the argv `orchestration worker-list --json --limit 100`, which has no `--full`.

Follow-up for the coordinator: run the one read-only call from a session that may call Orca, then compare the top-level keys of the first worker row with the table above; this check has not been done.
