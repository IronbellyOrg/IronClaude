# Wave 13: Close and return

`status --run <run dir> --final` closes the run and prints the result block last, once. Another session's run lock refuses it (`E-ITER-RUN-LOCKED`, exit 4, and nothing is written) unless the run is stopped, and it writes the status report as well as the result block. Only the `status` verb prints the block (for a stop, `status --stop`); a verb that stops prints just its `ITERPLAN` line. Without `--final`, `status --run <run dir>` writes a new status report from live reads and prints the same block. `status --stop <E-ITER code>` prints the block for a stop (leave `--run` out for a stop before any run). A stop that is a wait (`E-ITER-ROLE-UNRESOLVED`, `E-ITER-REVIEW-CAP`) prints one `DECISION NEEDED:` line and no block, and a usage stop (`E-ITER-USAGE`) and `E-ITER-NOT-A-PERSON-SESSION` print no block.

## Close

1. `--final` checks no wave and closes the run in whatever state it is. When no stop is recorded, the first wave that is stale or has not ended by its end check (wave 11: see `refs/apply.md`) is listed in `escalations` with the one next step (a first unended wave 8 or 12 is not listed), and each unbuilt wave that has its record line `wave <n> not built in this version` adds a sentence of its own. The outcome is `partial` when any entry is listed, and `stopped` when a stop is recorded.
2. The ClickUp step: when the config field `clickup_skill` is not `none` and that skill is installed (the installed command file `~/.claude/commands/sc/<value>.md` first, the project `.claude/commands/sc/<value>.md` second), a later version calls it with the `Skill` tool. This version does not: the record gets the one line `ClickUp: not called (not built in this version)`. That changes no outcome and fails no gate.
3. `result.md` is written from `templates/build/result.md`; then `record.md` gets `Status: complete` as its first line and the run lock is released; then `result.md` is written again and the status report is written. The lock is gone after this, and the verbs that work on the plan and `worker --take-over` need the run lock (`status` does not), so a run closed with `--final` cannot be resumed or taken over.

## The block

One root key, `iteration_plan_return`, with exactly nine keys, in this order:

| Key | Value |
|---|---|
| `run` | the run id, or null |
| `wave` | the last wave of the unbroken run of ended waves from 0, 0 to 13, or null |
| `outcome` | `complete`, `partial` or `stopped` |
| `plan` | the 12 hex plan code, or null until `plan/map.json` exists |
| `board` | `written`, `unchanged`, `closed`, `restricted`, `mismatches` as counts |
| `published` | `publish/<name>` of the first sub-folder (in sorted order) of the run's `publish/` folder, or null; nothing in this version creates one |
| `escalations` | a list of one sentence each: why it waits on a person and the one next step |
| `stop` | the E-ITER code of a stop, or null |
| `next` | one exact next action, or null |

`complete`: nothing waits on a person. `partial`: something does, and each item is in `escalations`; an unbuilt wave adds an escalation sentence that starts `wave <n> is not built`, so a run of this version ends `partial`. `stopped`: `stop` holds the code and `escalations` is empty. The block never names an agent or a model, and no bare issue number appears in it.

Print the block once, last, as a fenced yaml block, after every other line of the message.
