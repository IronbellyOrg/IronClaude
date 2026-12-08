# Paper accounting run under the standing order of 2026-12-04 (issue 771)

This is a paper run over an invented, finished fixture Run. Every id below is made up for this table. Each row names the walkthrough case of `tests/skills/test_worker_contract.py` (`_PM_WALKTHROUGH`) that pins its rule in the contract text of the Terminal settlement and Terminal accounting sub-bullets.

| Row | Issue and situation | Outcome under the rule | Walkthrough case that pins it |
|---|---|---|---|
| A | Issue A closed now, one Dispatch (d-A1), pull request merged, no hand-back pending | Released by the standing order; readback `released`; mark `terminal-released`; one line to the owner | a done closeout with a merged pull request releases after a readback |
| B | Issue B closed now, merged, but the person's own message orders the terminal kept | `terminal-retained` with `person-kept`; not released by the standing order | the person's own message orders the terminal kept |
| C | Issue C `left_open`, a hand-back instruction was written | `terminal-retained` with `handback-open`; nothing released | left_open or a hand-back round keeps with handback-open |
| D | Issue D closed now, merged, two Dispatches (d-D1, d-D2) | Both released by the standing order, one release each; no `asked` state exists; two `terminal-released` marks | several Dispatches are each handled |
| E | Issue E closed now, merged, another row is active on the same terminal handle | `terminal-pending` in state `waiting-on-person`, reason `shared-handle`; nothing released; returns to state `waiting` when the other row ends | a shared terminal handle waits |
| F | Issue F closed now, merged, no recorded Dispatch; a row found by the Task title | Reported once; `terminal-retained` with `identity-uncertain`; never released | a row with no recorded Dispatch is reported and never released |
| G | Finished level `none` worker with no issue (d-G1) | Counted on the second line with its Dispatch id; untouched | a finished level none worker is counted and never touched |

Totals per row class (rows A to F are the first set, row G is the second line):

- released: 3 Dispatches (issue A one, issue D two)
- retained per code: `person-kept` 1, `handback-open` 1, `identity-uncertain` 1
- waiting: 1 (`waiting-on-person`, `shared-handle`)
- unexplained: 0 (measured on the first set only)
- outside the rule: 1 (row G, second line, untouched)

Zero unexplained for the first set means every reclaimable row of an issue that reached a done closeout holds a settlement mark. The owner is told only for the second line when a new Dispatch id enters it (here d-G1 on its first wake).

This run proves nothing about what Orca does with a release: the installed release syntax and the live worker-list row fields were not read, and no release was run.
