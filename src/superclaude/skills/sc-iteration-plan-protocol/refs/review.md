# Waves 4 and 9: The review loop

A fresh reviewer checks the links (wave 4, target `links`) or the plan (wave 9, target `plan`) against live GitHub. The shared review engine `superclaude review` keeps the ledger; the driver only reads it. The worker wave number is 4 for `links` and 9 for `plan`. The worker loop is the section `The worker loop` of `refs/cards.md`, with that wave number. The ledger holds the cap of rounds.

For the `plan` target, first run `live` and `plan-writes` (`refs/approve.md`); a plan round refuses with `E-ITER-LIVE-STALE` while the live read or the write plan is missing or stale.

Per round:

1. `prepare qa --target <target> --root <checkout>`: it writes the candidate, the live files the target needs, the report stub and the prompt, and registers one reviewer. From round 2 it also writes `qa/<target>-fixmap-<n>.md`, the ledger rows that a ruling in force answers.
2. From round 2: `superclaude review ledger revise --ledger <ledger> --old qa/candidate-<target>-r<n-1>.md --new qa/candidate-<target>-r<n>.md --fixmap qa/<target>-fixmap-<n>.md`.
3. Start one `iterplan-worker` on the prompt, then `worker --wave <4|9> --end-check --root <checkout>`. A replacement reviewer is a second worker id on the same round stub: the replacement start of `refs/cards.md`, or `prepare qa` run again for the same round (with `--rebuild` once a worker had started the stub). Here `check qa` stalls with `E-ITER-WORKER-STALLED` as soon as a report fails and two worker ids have held the stub, so after a restart the first failed report already stalls, with no replacement.
4. `check qa --target <target>`: judges the report and flips it to `Status: complete` only when it passes.
5. From the run folder: `superclaude review merge --ledger <ledger> --doc qa/candidate-<target>-r<n>.md --round <n> --report qa=qa/<target>-r<n>.md --out qa/<target>-r<n>-merged.md`, then `superclaude review ledger verdict --ledger <ledger>`. Exit 0 is PASS, exit 10 is REVISE and exit 11 is ESCALATE.

A `safety`, `data-loss`, `missing-requirement` or unreadable row must be resolved; only `other` rows (Decision rows) can be accepted. After a verdict that is not PASS, repair the cause with a ruling that names the ledger row (`<target>:<ledger id>`) or by rebuilding an earlier wave, then run the next round. A change of a team file key that feeds the loop, or of the facts it stands on, starts a new ledger.

## The cap wait

When the ledger holds its cap of rounds, or its last decision is ESCALATE, `prepare qa` exits 5 with `E-ITER-REVIEW-CAP` and one `DECISION NEEDED:` line naming the blocking rows still open, or saying none is open. `brief`, `ruling approve` and `apply --approved` raise the same wait while such a strict row is unresolved; it is fixed, never accepted. With only Decision rows left at the cap, the approver names each open Decision row in the approval line as `accept-findings <target>:<id>` (`refs/approve.md`). After the approval is recorded, the session runs `superclaude review ledger defer --ledger <ledger> --lid <id> --reason <text>` for each named Decision row, and for no other row.
