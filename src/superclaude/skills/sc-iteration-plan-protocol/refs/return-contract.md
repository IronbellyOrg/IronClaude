# Wave 13: Close and return

`status --run <run dir>` prints the first wave not ended (`resume`: where a resume starts) and the result block last, once. `status --run <run dir> --final` closes the run (the first line of `record.md` becomes `Status: complete`, and `result.md` holds the block). `status --stop <E-ITER code>` prints the block for a stop. Only the `status` verb prints the block; a verb that stops prints its `ITERPLAN` line and no block, and a wait adds its `DECISION NEEDED:` line. A usage stop and a wait code print no block (`status --stop` of a wait code prints its `DECISION NEEDED:` line instead).

## The block

One root key, `iteration_plan_return`, with exactly nine keys, in this order:

| Key | Value |
|---|---|
| `run` | the run id, or null |
| `wave` | the last wave of the unbroken run of ended waves from 0, 0 to 13, or null |
| `outcome` | `complete`, `partial` or `stopped` |
| `plan` | the 12 hex plan code, or null until `plan/map.json` exists |
| `board` | `written`, `unchanged`, `closed`, `restricted`, `mismatches` as counts, from the last outcome of each row of `apply-log.tsv` |
| `published` | always null: this skill has no publish wave |
| `escalations` | a list of one sentence each: why it waits on a person and the one next step |
| `stop` | the E-ITER code of a stop, or null |
| `next` | one exact next action, or null |

`complete`: the board write is read back and nothing waits on a person. `partial`: something does, and each item is in `escalations`. `stopped`: `stop` holds the code and `escalations` is empty.

Once the board write is verified (wave 11 ended), `next` names the call of the ClickUp skill for the session to run and relay: `/sc:<clickup skill> --plan-run <run dir> --iteration <iteration id>` (the skill name is the `clickup_skill` of the team file, default `iteration-clickup`; the iteration id is `iteration.id` of `facts.json`). This skill makes no ClickUp call or write.

Print the block once, last, as a fenced yaml block, after every other line of the message.

## Close

After `apply --approved` ends wave 11, run `status --run <run dir> --final`. It closes the run and writes `result.md`. Then run the ClickUp call from `next`, and put its result block in `escalations` and `next` of the message. A run is `complete` only when the board write is read back, nothing waits on a person, and that call was made and relayed.

## Run files the ClickUp skill reads

All under `<run dir>`: `facts.json` (iteration id, title, start, end), `config.lock.json` (the team file as used: people, features, time zone), `plan/map.json` (schema `iteration-plan-map/1`: features, tasks, stories), `keys.tsv`, `approvals.tsv` (the column `plan_code` binds each approval to a plan), `state.json` and the folder `handoff/` (`owners/`, `features/`, `stories/`, `stories.json`). Do not change the names or the columns.
