# Wave 13: Close and return

`status --run <run dir> --final` closes the run and prints the result block last, once. Without `--final`, `status --run <run dir>` needs no run lock, writes a new status report and prints the same block. `status --stop <E-ITER code>` prints the block for a stop. Only the `status` verb prints the block; a verb that stops prints its `ITERPLAN` line and no block, and a wait adds its `DECISION NEEDED:` line. A usage stop, `E-ITER-NOT-A-PERSON-SESSION` and a wait code print no block (`status --stop` of a wait code prints its `DECISION NEEDED:` line instead).

`--final` checks no wave and closes the run in whatever state it is (it is refused while another session holds a run that has not stopped), so a closed run cannot be resumed or taken over. Anything unfinished in a run that has not stopped is listed in `escalations` with its one next step and the outcome is `partial`. In this version every run that has not stopped ends `partial`, because waves 8 and 12 are not built and each is listed in `escalations`; the `next` text for them (install a later increment of the skill, then resume this run) cannot be followed once `status --final` has closed the run.

## The block

One root key, `iteration_plan_return`, with exactly nine keys, in this order:

| Key | Value |
|---|---|
| `run` | the run id, or null |
| `wave` | the last wave of the unbroken run of ended waves from 0, 0 to 13, or null |
| `outcome` | `complete`, `partial` or `stopped` |
| `plan` | the 12 hex plan code, or null until `plan/map.json` exists |
| `board` | `written`, `unchanged`, `closed`, `restricted`, `mismatches` as counts, from the last state of each action of the apply journal |
| `published` | `publish/<name>` of the first sub-folder of the run's `publish/` folder, or null |
| `escalations` | a list of one sentence each: why it waits on a person and the one next step |
| `stop` | the E-ITER code of a stop, or null |
| `next` | one exact next action, or null |

`complete`: nothing waits on a person. `partial`: something does, and each item is in `escalations`. `stopped`: `stop` holds the code and `escalations` is empty.

Print the block once, last, as a fenced yaml block, after every other line of the message.
