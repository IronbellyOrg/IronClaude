# Wave 13: Close and return

`status --run <run dir> --final` closes the run and prints the result block last, once. Without `--final`, `status --run <run dir>` writes a new status report from live reads and prints the same block. `status --stop <E-ITER code>` prints the block for a stop (leave `--run` out for a stop before any run). A stop that is a wait (`E-ITER-ROLE-UNRESOLVED`, `E-ITER-REVIEW-CAP`) prints one `DECISION NEEDED:` line and no block, and a usage stop and `E-ITER-NOT-A-PERSON-SESSION` print no block.

## Close

1. Every wave up to 12 has ended by its end check (wave 11: a clean `apply --approved` and `ready-check`), or has the one record line `wave <n> not built in this version`.
2. The ClickUp step: when the config field `clickup_skill` is not `none` and that skill is installed (the installed command file `~/.claude/commands/sc/<value>.md` first, the project `.claude/commands/sc/<value>.md` second), a later version calls it with the `Skill` tool. This version does not: the record gets the one line `ClickUp: not called (not built in this version)`. That changes no outcome and fails no gate.
3. `result.md` is written from `templates/build/result.md`, and `record.md` gets `Status: complete` as its first line, last of all. The run lock is released.

## The block

One root key, `iteration_plan_return`, with exactly nine keys, in this order:

| Key | Value |
|---|---|
| `run` | the run id, or null |
| `wave` | the last wave of the unbroken run of ended waves from 0, 0 to 13, or null |
| `outcome` | `complete`, `partial` or `stopped` |
| `plan` | the 12 hex plan code, or null |
| `board` | `written`, `unchanged`, `closed`, `restricted`, `mismatches` as counts |
| `published` | the publish folder, or null |
| `escalations` | a list of one sentence each: why it waits on a person and the one next step |
| `stop` | the E-ITER code of a stop, or null |
| `next` | one exact next action, or null |

`complete`: nothing waits on a person. `partial`: something does, and each item is in `escalations`; an unbuilt wave adds `wave <n> is not built`, so a run of this version ends `partial`. `stopped`: `stop` holds the code. The block never names an agent or a model, and no bare issue number appears in it.

Print the block once, last, as a fenced yaml block, after every other line of the message.
