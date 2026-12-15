# Wave 8: Handoffs, owner files and regression check

Scaffolding: this wave is not built in this version. It is declared here so that the wave table, the end check and the result block stay complete.

What happens instead:

- The verbs `build handoffs` and `check handoffs` print a not-built line and exit 2. They write nothing, except that when `--run` names a run this session holds and `record.md` lacks the line `wave 8 not built in this version`, the verb appends it (a run that is missing, held by another session, without a lock or stopped is skipped with no error and no line). `prepare qa --target handoffs` and `check qa --target handoffs` also print the not-built line and exit 2, but only with a `--run` this session holds that is not stopped (without `--run` or without `--target` they give `E-ITER-USAGE`, exit 2; a `--run` that is not a run gives `E-ITER-RUN-NOT-FOUND`, exit 2; a run another session holds, or a run with no lock, gives `E-ITER-RUN-LOCKED`, exit 4; a stopped run gives the code of its stop, exit 4, with no not-built line, no record line and no receipt); they add a line to `record.md` and a receipt, and never the wave 8 line.
- The wave ends when `record.md` holds the one line `wave 8 not built in this version`. The driver writes it when it takes in the run.
- Plan files stay in the run folder (`PLAN.md` and `overview/`). An empty or missing `handoff/` folder adds nothing to the plan hash. The hash already covers the fenced body of every file under `handoff/` in this version (the lines after a line holding `BUILT-START` up to the next line holding `BUILT-END`, or to the end of the file when none follows; a file whose name starts with `.tmp-` is left out, and a file with no such lines still counts through its path), so a file put there by hand changes the plan code, and no verb of this version makes one; when this wave is built, its files are covered the same way, so the plan code then changes.
- Until it is built, the approval brief names each story's launch route; for a manual story it says to claim it by hand.
- Wave 13 reports `outcome: partial` with an escalation sentence that starts `wave 8 is not built`, while the run is not stopped (a stopped run reports `stopped` and lists no escalation).

Do not write owner files, feature files or story files by hand, and do not call the generators of a later version.
