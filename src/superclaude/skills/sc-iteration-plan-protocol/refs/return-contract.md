# Wave 13: Close and return

`status --run <run dir> --final` closes the run and prints the result block last, once. Another session's run lock refuses it (`E-ITER-RUN-LOCKED`, exit 4, and nothing is written) unless the run is stopped, and it writes the status report as well as the result block. Only the `status` verb prints the block (for a stop, `status --stop`); a verb that stops prints just its `ITERPLAN` line. Without `--final`, `status --run <run dir>` writes a new status report from live reads and prints the same block. `status --stop <E-ITER code>` prints the block for a stop and exits 0 (leave `--run` out for a stop before any run, with `--stop` and without `--final`: the block then has `run`, `wave` and `plan` null, board counts of zero, no escalation and the `next` text `fix the cause the message names, then run the command again`). With a run, the `next` text of a stop is `fix the cause the message names, then resume`, except for `E-ITER-OVERWRITE-REFUSED`, where it is `reinstall the skill if a file changed, then start a new run with intake`. The result line of `status` with a run carries `run`, `dir`, `outcome`, `wave`, `plan`, `report`, `final` and `next` (`status --stop` with no run carries only `outcome` and `stop`). A stop that is a wait (`E-ITER-ROLE-UNRESOLVED`, `E-ITER-REVIEW-CAP`) prints one `DECISION NEEDED:` line and no block (exit 5; every code with exit 5 in the error table is such a wait), and a usage stop (`E-ITER-USAGE`) and `E-ITER-NOT-A-PERSON-SESSION` print no block (`status --stop` then exits 2).

## Close

1. `--final` checks no wave and closes the run in whatever state it is. When no stop is recorded, the first wave that is stale or has not ended by its end check (wave 11: see `refs/apply.md`) is listed in `escalations` with the one next step (a first stale or unended wave 8 or 12 is not listed; a stale or unended wave 10 is listed as the approval wait), and each unbuilt wave that has its record line `wave <n> not built in this version` adds a sentence of its own. Between them, in this order, come: one sentence naming every unresolved `safety`, `data-loss`, `missing-requirement` or unreadable review row of the plan or links review; one entry for each failed, interrupted (`intent`), drifted or restricted write of the apply journal, with its one next step; each story the watcher would skip, from `ready-check.md`; and the board counts, when any of `closed`, `restricted` or `mismatches` is not zero. The outcome is `partial` when any entry is listed, and `stopped` when a stop is recorded.
2. The ClickUp step: when the config field `clickup_skill` is not `none` and that skill is installed (the installed command file `~/.claude/commands/sc/<value>.md` first, the project `.claude/commands/sc/<value>.md` second), a later version calls it with the `Skill` tool. This version does not: the record gets the one line `ClickUp: not called (not built in this version)` (once, whatever `clickup_skill` holds and whether or not that skill is installed, and only when the run lock exists). That changes no outcome and fails no gate.
3. `result.md` is written from `templates/build/result.md`; then, only when the run lock exists (a run with none was already closed: no flip and no ClickUp line), `record.md` gets `Status: complete` as its first line and the run lock is released; then `result.md` is written again and the status report is written. The lock is gone after this, and the verbs that work on the plan and `worker --take-over` need the run lock (`status` does not), so a run closed with `--final` cannot be resumed or taken over.

## The block

One root key, `iteration_plan_return`, with exactly nine keys, in this order:

| Key | Value |
|---|---|
| `run` | the run id, or null |
| `wave` | the last wave of the unbroken run of ended waves from 0, 0 to 13, or null |
| `outcome` | `complete`, `partial` or `stopped` |
| `plan` | the 12 hex plan code, or null until `plan/map.json` exists |
| `board` | `written`, `unchanged`, `closed`, `restricted`, `mismatches` as counts, from the last state of each action of the apply journal: `verified` counts as written, `already-correct` as unchanged, `skipped-closed` as closed, `restricted` as restricted, and `drift` and `failed` both as mismatches; `left-alone` and `intent` count nowhere |
| `published` | `publish/<name>` of the first sub-folder (in sorted order) of the run's `publish/` folder, or null; nothing in this version creates one |
| `escalations` | a list of one sentence each: why it waits on a person and the one next step |
| `stop` | the E-ITER code of a stop, or null |
| `next` | one exact next action, or null |

`complete`: nothing waits on a person. `partial`: something does, and each item is in `escalations`; an unbuilt wave adds an escalation sentence that starts `wave <n> is not built`, so a run of this version ends `partial`. `stopped`: `stop` holds the code and `escalations` is empty. The block never names an agent or a model, and no bare issue number appears in it.

Print the block once, last, as a fenced yaml block, after every other line of the message.
