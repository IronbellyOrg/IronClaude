# Rulings received while building (coordinator, 2026-12-27; the plan text and its hash are unchanged)

"The five open points: accept all five as built, state the isolation limit in the result (decide run 20261227T202916Z-1667-five-points, my decision, not owner words). Paid runs are authorized by the owner; after your build send me the two command lines and I start them, or start them yourself if your guard allows, within the 150 USD cap."

Done as: `PLAN.md` says the result must state the isolation limit. The worker does not start the paid runs: its launch guard blocks starting `claude` sessions, and running them through `run.py` would get around it.

## J5 and J6 passes confirmed (2026-12-27, by the coordinator, not by the owner)

"I checked the two final trees: J5 has --by-title in cli.py ordering by title ignoring case; J6 store.py add() now appends without the one-per-title refusal; both results have all four hidden checks true and no refused edits. You may record them as confirmed by the coordinator, not by the owner (the owner wrote on 2026-12-27: "for my approvals coming up, run /sc:decide and decide for yourself"; this is a checked fact, so no decide run)."

## F3 moved (2026-12-27, coordinator decision 20261227T220356Z-1667-f3-move, not the owner)

"A. Use the second and last change to move F3 into the implement skill, commit, and send me the rerun command; I start it. It counts as caught only if it is caught for its own reason."

## F3 repeated once (2026-12-27, coordinator decision 20261227T221543Z-1667-f3-retry, not the owner)

"A, once. I started the same command [...]. If it is refused again, report and stop."

## J4 options (2026-12-27, coordinator decision 20261227T222647Z-1667-j4-options, not the owner)

"A. State the four cases in J4's issue text, say in PLAN.md that the job was adjusted after seeing results, rerun the free known-right-answer check, commit, and send me the two run commands; I start them. If J4 is refused again after this, take C."

## `PROOF.md` sentence accepted (2026-12-27, coordinator decision 20261227T234755Z-1667-proof-sentence, not the owner)

"Yes to your question: I checked the exit code 4 sentence against run.py and it is accurate; save the failing runs, rerun the last review and archive, changing no frozen file."

## Failing runs saved after the fact (2026-12-27)

`t3-red-proof.md`, `t4-red-faults.md`, `t3-red-stop-reason.md` and `t3-red-lock.md` were run after the changes were made, in a temporary copy of the suite (`.dev/eval-workspaces/_red-copy`, removed afterwards) with one thing put back in each: `PROOF.md` from before the cap option (`ce6f55beac^`), fault F3 from before its move (`883e0498a9^`), `schedule.py` from before the review fix (`42f7a2e014^`), and `run.py` with the lock line of `reserve` removed.
