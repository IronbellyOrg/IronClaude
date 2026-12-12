# Revision 2 log

- old package: TASK-WF-designSpec-20261211-050041
- new package: TASK-WF-designSpec-20261211-121955
- old plan sha256: 55e98b1ea232c2bf98bb017d3b9aba78272085c02290a84167fe2406e04a9400
- review report: .dev/reflect/pre-designSpec-20261211050402/adversarial/merged-output.md
- finding_counts: {"blocking": 5, "label_high": 0, "medium": 7, "note": 1}

## Fix map

# Fix map (second repair: package TASK-WF-designSpec-20261211-050041 to TASK-WF-designSpec-20261211-121955)

Reviser (workflow-reviser, Read/Edit/Grep/Glob only) repaired the blocking findings F1 to F5 of `.dev/reflect/pre-designSpec-20261211050402/adversarial/merged-output.md`:

```fixmap-v1
{"id": "F1", "action": "applied", "reason": "Task 9: a builder kept in commands.py covers the Run binding with its Run-ledger fallback and the SweepContext setup (lines 543-580) and is called by run and by Module.gather; neighbouring moved-block, binding and reviewer-note sentences changed; gather-to-output test added."}
{"id": "F2", "action": "applied", "reason": "Tasks 8 and 13: 'a deadline kill gives failed' replaced by 'a module that raises past its deadline gives failed; a worker or group kill writes nothing, running stays and the next tick records interrupted'; the ignore-deadline test asserts interrupted."}
{"id": "F3", "action": "applied", "reason": "Constraints gate G: each baseline-failing id is rerun once at every gate and stays excluded only when it fails the same way as recorded."}
{"id": "F4", "action": "applied", "reason": "Task 9: _publish, _publish_latest, _trim_history, HISTORY_RETENTION_SECONDS, LATEST_LOCK_WAIT_S and _PublishError stay in commands.py, read at call time; three patch targets added to the still-land bullet."}
{"id": "F5", "action": "applied", "reason": "Tasks 3 and 10: each CliRunner test sets SUPERCLAUDE_RUN_LEDGER, XDG_STATE_HOME and --ledger under tmp_path and asserts the real paths untouched."}
```

Owner-ordered additions made by the coordinator session on the same private copy (the owner agreed to apply the 13 repair texts; the reviser agent leaves Medium findings alone), in the same Edit pass:

- F1 consistency: the moved block is split at its stage labels (gather runs collect, process runs classify_all, output runs the rest); the wrapper error carries the stage of the step that raised.
- M1: Task 14 depends on Task 10; failure_count rule and test in Task 13.
- M2: Constraints, order with issue 1285: no parallel worktrees on the same files; the second plan starts from the first's merge commit on integration.
- M3: Task 10: relay_command keeps both _monotonic() calls and passes the timeout in ModuleContext.params.
- M4: Tasks 11 and 13: the running record and the interrupted rewrite copy last_success_at, last_complete_scan_at and failure_count; kill-point test asserts them.
- M5: Tasks 18 and 19: 300 s is the declared cadence of a tick not yet scheduled; WC-16 stays live and is named as a fourth schedule source.
- M6: Task 13: the child is started as [sys.executable, '-m', 'superclaude.cli.engine.worker', ...], no new click command, argv tested.
- M7: Task 15: the send policy defines subject and body as DOTALL free text, accepted vectors include a real format_body output.
