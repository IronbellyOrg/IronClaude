# Recapture of the saved records under the owner the plan names (2026-12-27)

Why: the first FINAL review (`./artifacts/final-1.md`) found that the plan's constraint names evidence owner `TASK-WF-part04Source-20261227-073112`, while task 1's records and some later ones were filed under `...-080509`.

What was done: each of the 14 saved raw logs was copied and filed again with `superclaude evidence capture --from` under the named owner. No command or test was run again. The sha256 of every new raw log equals the old one.

What a refiled header loses: `--from` records `argv: (none)`, `exit code: none`, `result: not-run`. That means "not run by this capture", not that the original command did not run. The original header of every record, with its argv, exit code, result and old raw log path, is kept unchanged in `./artifacts/superseded-summaries/`.

Files: `t1-red`, `t1-green`, `t1-diff`, `t1-lint`, `t2-green-first`, `t2-green-second`, `t2-speed-compare`, `t2-speed-rerun`, `t2-speed-rerun2`, and the review prompts `retries/T1/prompt-1-1`, `retries/T2/prompt-1-1` and `1-2`, `retries/T3/prompt-1-1` and `1-2`.

Who chose this: the worker. The coordinator was asked (msg_4d0db8b4b544) and the automatic reply (msg_ed9f19e20760) said "Decide it yourself and say what you chose when you report." It is not an acceptance or a ruling by the owner.

Later (msg_cf296bcfe7c4, after the refiling and the second final review): the coordinator answered "Recapture: file the same saved logs again under the named package, no test rerun, then a new final review. Say in the note that the logs are the same files refiled." The logs are the same files refiled: same bytes, same sha256, no test run again.
