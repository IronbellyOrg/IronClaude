# Waves 4 and 9: The review loop

A fresh reviewer checks the links (wave 4, target `links`) or the plan (wave 9, target `plan`) against live GitHub. The shared review engine `superclaude review` keeps the ledger; the driver only reads it. The worker wave number is 4 for `links` and 9 for `plan`. The worker loop is the section `The worker loop` of `refs/cards.md`, with that wave number. At most three rounds run.

For the `plan` target, first run `live` and `plan-writes` (`refs/approve.md`); a round refuses a plan whose map or rulings changed after them (`E-ITER-LIVE-STALE`, exit 4). Then, per round:

1. `prepare qa --target <target> --root <checkout>`: reads the live files the target needs into `qa/live/<target>/`, joins the candidate into `qa/candidate-<target>-r<n>.md`, writes the stub `qa/<target>-r<n>.md` and the prompt, and registers one reviewer. Its result line gives `ledger=<path>` and `round=<n>`. From round 2 it also writes `qa/<target>-fixmap-<n>.md`. A fourth round is refused with `E-ITER-REVIEW-CAP`.
2. From round 2: `superclaude review ledger revise --ledger <ledger> --old qa/candidate-<target>-r<n-1>.md --new qa/candidate-<target>-r<n>.md --fixmap qa/<target>-fixmap-<n>.md`.
3. Start one `iterplan-worker` on the prompt, then `worker --wave <4|9> --end-check --root <checkout>`. A report that fails `check qa` gets one replacement reviewer; a second failure is `E-ITER-WORKER-STALLED`.
4. `check qa --target <target>`: refuses an anchor that is not in the candidate, a fill marker left, a missing or unclosed `findings-v1` block, a category outside `safety`, `data-loss`, `missing-requirement`, `other`, a non-blocking `safety` or `missing-requirement` finding, and a `prior` line naming no ledger row. Only a passing report is flipped to `Status: complete`.
5. From the run folder: `superclaude review merge --ledger <ledger> --doc qa/candidate-<target>-r<n>.md --round <n> --report qa=qa/<target>-r<n>.md --out qa/<target>-r<n>-merged.md`, then `superclaude review ledger verdict --ledger <ledger>`. Exit 0 is PASS.

Rows of the ledger carry the category of their strictest member. `safety`, `data-loss` and `missing-requirement` rows must be resolved; only `other` rows (Decision rows) can be accepted. A ledger with any `deferred` row is "accepted at the cap", recorded as such in `record.md`, and is never PASS.

After a verdict that is not PASS, repair the cause: a ruling that names the ledger row (`<target>:<ledger id>`), or a rebuilt earlier wave. A ruling keeps the ledger; an amended team file or a refresh starts a new ledger named by the new input hash. Then run the next round.

## The cap wait

When the ledger holds three rounds, or its verdict is ESCALATE, with rows still blocking, `prepare qa` and `brief` exit 5 with `E-ITER-REVIEW-CAP` and one `DECISION NEEDED:` line naming each blocking row with its category. The approver either accepts the Decision rows (the session then runs `superclaude review ledger defer --ledger <ledger> --lid <id> --reason <text>` for each, only for rows whose strictest category is `other`) or changes an input. Rows of the other three categories are never deferred. While one is open, `brief`, `ruling approve` and every later write step refuse.

## Ends when

Wave 4: the links ledger holds PASS with no `deferred` row, or the wait was answered. Wave 9: the same for the plan ledger (gates G5 and G10).
