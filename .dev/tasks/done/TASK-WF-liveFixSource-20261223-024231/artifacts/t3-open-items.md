# Open items the completion message repeats (T3.AC4, R1:M-1)

The completion message of this run (the final chat message, the `worker_done` message and the coordinator's closing report) repeats these open items. The message is written after the last task, so this file holds the wording it will carry, and `return-contract.yaml` of this package lists the same items under `unresolved`.

1. The 90 s time budget of the live re-run is not yet measured. The sweep reads every page of a concise worker list now, so it makes more `worker-show` calls than the 103 of the failing live run, and a `--full` show was not timed. The coordinator's live re-run after the merge shows whether any source row says `time budget reached`.
2. What an Orca without `--full` answers was not observed. A refused flag leaves the Orca rows "could not determine" with a reason on each `orca worker-show <id>` source row (Test B).
3. Whether `worker-list --json --full` exists and returns nested rows with a `page` object was not observed. The plan does not depend on it.
